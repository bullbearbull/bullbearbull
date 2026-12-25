"""3D 장면(scene.webp)에 모아 둔 대사 중 무작위로 고른 말풍선을 얹어 움직이는 그림을 만든다. 필요한 것은 Pillow 하나."""
from __future__ import annotations

import html
import json
import random
import re
import sys
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageSequence

HERE = Path(__file__).parent
W, H, FPS = 1200, 460, 12
BOX = (500, 26, 1152, 254)
THEMES = {
    "light": dict(bg="#EEF2F9", box="#FFFFFF", line="#D9E0EC", ink="#2B3240", sub="#7A8496", key="#4A78BE", desk=1.0),
    "dark": dict(bg="#161B24", box="#222936", line="#354052", ink="#E6EAF2", sub="#95A0B4", key="#8FB4EC", desk=0.80),
}
# 말풍선: 나타남, 반응 쓰기 시작, 사라짐(초)
BEATS = (("news", "Reading the news", 1.9, 4.5, 7.1), ("paper", "Reading a paper", 9.7, 12.5, 15.7))


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(HERE / "fonts" / f"Pretendard-{weight}.ttf"), size)


def wrap(text: str, f: ImageFont.FreeTypeFont, width: int, lines: int) -> list[str]:
    out, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if f.getlength(trial) <= width:
            cur = trial
            continue
        if cur:
            out.append(cur)
        while f.getlength(word) > width:
            cut = next(i for i in range(len(word), 0, -1) if f.getlength(word[:i]) <= width)
            out.append(word[:cut])
            word = word[cut:]
        cur = word
    out.append(cur)
    if len(out) > lines:
        last = out[lines - 1]
        while f.getlength(last + "…") > width:
            last = last[:-1]
        out = out[: lines - 1] + [last.rstrip() + "…"]
    return out


def bubble(img: Image.Image, t: float, item: dict, label: str, beat: tuple, c: dict) -> None:
    start, react, end = beat
    if not start <= t < end:
        return
    alpha = min(1.0, (t - start) / 0.25, (end - t) / 0.25)
    s = 2
    layer = Image.new("RGBA", (W * s, H * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = (v * s for v in BOX)
    d.polygon([(x0 + 4, y0 + 280), (x0 - 40, y0 + 342), (x0 + 4, y0 + 342)], fill=c["box"], outline=c["line"], width=2 * s)
    d.rounded_rectangle([x0, y0, x1, y1], 22 * s, fill=c["box"], outline=c["line"], width=2 * s)
    d.polygon([(x0 + 8, y0 + 284), (x0 - 32, y0 + 339), (x0 + 8, y0 + 339)], fill=c["box"])
    px, width = x0 + 34 * s, x1 - x0 - 68 * s
    small, mid, big = font("Regular", 19 * s), font("Regular", 23 * s), font("Regular", 28 * s)
    dots = "." * (int(t * 3) % 4) if t < react else ""
    d.text((px, y0 + 24 * s), label + dots, font=small, fill=c["key"])
    src = item["source"]
    d.text((x1 - 34 * s - small.getlength(src), y0 + 24 * s), src, font=small, fill=c["sub"])
    y = y0 + 56 * s
    for line in wrap(item["title"], mid, width, 2):
        d.text((px, y), line, font=mid, fill=c["sub"])
        y += 32 * s
    y = y0 + 134 * s
    if t >= react:
        n = int((t - react) * 26)
        left = n
        parts = re.split(r"(?<=[.?!…])\s+", item["reaction"])  # 두 문장이면 문장마다 한 줄
        rows = parts if len(parts) == 2 and all(big.getlength(p) <= width for p in parts) else wrap(item["reaction"], big, width, 2)
        for line in rows:
            part = line[: max(0, left)]
            d.text((px, y), part, font=big, fill=c["ink"])
            if 0 <= left < len(line):
                cx = px + big.getlength(part) + 4 * s
                d.rectangle([cx, y + 5 * s, cx + 2 * s, y + 33 * s], fill=c["key"])
            left -= len(line)
            y += 40 * s
    layer = layer.resize((W, H), Image.LANCZOS)
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(layer)


def build(today: dict, out: Path) -> None:
    scene = [f.convert("RGBA") for f in ImageSequence.Iterator(Image.open(HERE / "scene.webp"))]
    out.mkdir(parents=True, exist_ok=True)
    mask = Image.new("L", (W * 2, H * 2), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W * 2 - 1, H * 2 - 1], 40, fill=255)
    mask = mask.resize((W, H), Image.LANCZOS)
    note = font("Regular", 16)
    stamp = f"AI-generated · {today['date']}"
    for name, c in THEMES.items():
        frames = []
        for i, fg in enumerate(scene):
            img = Image.new("RGBA", (W, H), c["bg"])
            if c["desk"] < 1:
                r, g, b, a = fg.split()
                k = c["desk"]
                fg = Image.merge("RGBA", [ch.point(lambda v: int(v * k)) for ch in (r, g, b)] + [a])
            img.alpha_composite(fg)
            for key, label, *beat in BEATS:
                bubble(img, i / FPS, today[key], "Reading AI launches" if today[key]["kind"] == "service" else label, tuple(beat), c)
            d = ImageDraw.Draw(img)
            d.text((W - 24 - note.getlength(stamp), H - 28), stamp, font=note, fill="#8A7F72" if name == "light" else "#4A443C")
            img.putalpha(mask)
            frames.append(img)
        frames[0].save(out / f"pet-{name}.webp", save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, quality=78, method=4)


def pick(lines: list[dict]) -> dict:
    """신문 장면에는 뉴스나 새 AI 서비스, 노트북 장면에는 논문. 되도록 한쪽은 영어를 섞은 한국어, 한쪽은 전부 영어로."""
    def korean(x: dict) -> bool:
        return bool(re.search("[가-힣]", x["reaction"]))

    paper = [x for x in lines if x["kind"] == "paper"]
    shelves = [group for k in ("news", "service") if (group := [x for x in lines if x["kind"] == k])]
    pairs = [(group, a, b) for group in range(len(shelves)) for a in shelves[group] for b in paper]
    pairs = [x for x in pairs if korean(x[1]) != korean(x[2])] or pairs
    want = random.choice(sorted({korean(x[1]) for x in pairs}))  # 어느 쪽이 영어인지도 번갈아
    pairs = [x for x in pairs if korean(x[1]) == want]
    shelf = random.choice(sorted({x[0] for x in pairs}))
    _, first, second = random.choice([x for x in pairs if x[0] == shelf])
    return {"news": first, "paper": second, "date": datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")}


def link(today: dict, readme: Path) -> None:
    """README의 표시 사이에, 지금 그림에 나온 글의 원문 링크를 넣는다. 그림을 누르면 논문으로 간다."""
    def href(item: dict) -> str:
        if urllib.parse.urlsplit(item["url"]).scheme not in ("http", "https"):
            raise ValueError("http(s) 주소가 아닙니다")
        return html.escape(urllib.parse.quote(item["url"], safe=":/?&=#%~+,;@!$*-._()"), quote=True)

    def name(item: dict) -> str:
        title = item["title"] if len(item["title"]) <= 60 else item["title"][:59].rstrip() + "…"
        return "".join(f"&#{ord(ch)};" if ch in "\\`*_[]~|@#:<>&'\"" else ch for ch in title)

    text = readme.read_text("utf-8")
    start, end = "<!-- pet:start -->", "<!-- pet:end -->"
    before, rest = text.split(start, 1)
    inside, after = rest.split(end, 1)
    inside = re.sub(r'<a href="[^"]*">\n(\s*<picture>)', lambda m: f'<a href="{href(today["paper"])}">\n{m[1]}', inside, count=1)
    line = " · ".join(f'<a href="{href(today[k])}">{name(today[k])}</a>' for k in ("news", "paper"))
    inside = re.sub(r"<sub>.*?</sub>", lambda _: f"<sub>{line}</sub>", inside, count=1, flags=re.S)
    readme.write_text(before + start + inside + end + after, "utf-8")


if __name__ == "__main__":
    today = pick(json.loads((HERE / "lines.json").read_text("utf-8"))["lines"])
    build(today, Path(sys.argv[1] if len(sys.argv) > 1 else "out"))
    if len(sys.argv) > 2:
        link(today, Path(sys.argv[2]))
