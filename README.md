<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/bullbearbull/bullbearbull/main/assets/banner-dark.svg">
  <img src="https://raw.githubusercontent.com/bullbearbull/bullbearbull/main/assets/banner-light.svg" alt="정민우 Jeong Minwoo. 금융/시계열 데이터 분석, DX/AX, Quant" width="100%">
</picture>

데이터 수집·구조화·저장과 에이전트 자동화를 다루는 **Automatics**를 개발하고 있습니다.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-minwoo--j-0A66C2)](https://www.linkedin.com/in/minwoo-j-4a1034205)

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![PyTorch Lightning](https://img.shields.io/badge/PyTorch_Lightning-792EE5?logo=lightning&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?logo=huggingface&logoColor=black)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?logo=duckdb&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)

</div>

## Automatics · 개발 진행 중

데이터 파이프라인과 에이전트 실행 환경을 네 프로젝트로 나누어 개발합니다.

| 프로젝트 | 설계와 구현 | 기술 |
| --- | --- | --- |
| **[AutomaticREST](https://github.com/bullbearbull/AutomaticREST)**<br>개발 초기<br>![최근 커밋](https://img.shields.io/github/last-commit/bullbearbull/AutomaticREST?label=%EC%B5%9C%EA%B7%BC%20%EC%BB%A4%EB%B0%8B) | **금융·공공 API 수집 파이프라인**<br>ECOS·OpenDART·SEC EDGAR 등 외부 연결 14개. 허용한 연결로만 요청하고, 호출 한도 제어, 조각 단위 저장과 이어받기, 해시로 이은 감사 로그를 갖춤 | Python 표준 라이브러리<br>SQLite |
| **[AutomaticETL](https://github.com/bullbearbull/AutomaticETL)**<br>베타<br>![최근 커밋](https://img.shields.io/github/last-commit/bullbearbull/AutomaticETL?label=%EC%B5%9C%EA%B7%BC%20%EC%BB%A4%EB%B0%8B) | **문서·정형 데이터 구조화 엔진**<br>LLM 없이 열 유형과 PK·FK를 추론해 DDL·ERD·적재 계획을 생성. 스캔·차트 영역에만 레이아웃 탐지와 OCR·VLM을 적용 | Python · DuckDB<br>sqlglot · ONNX |
| **[AutomaticDB](https://github.com/bullbearbull/AutomaticDB)**<br>개발 초기<br>![최근 커밋](https://img.shields.io/github/last-commit/bullbearbull/AutomaticDB?label=%EC%B5%9C%EA%B7%BC%20%EC%BB%A4%EB%B0%8B) | **PostgreSQL 접근 통제 미들웨어**<br>패스키 인증과 범위·기한 제한 토큰, SQL을 받지 않는 조회 API, 적재 전 검증과 파일 단위 롤백, 고유식별정보 암호화 분리 저장 | FastAPI · psycopg<br>WebAuthn |
| **[COW-harness](https://github.com/bullbearbull/COW-harness)**<br>공개 전 개발 버전<br>![최근 커밋](https://img.shields.io/github/last-commit/bullbearbull/COW-harness?label=%EC%B5%9C%EA%B7%BC%20%EC%BB%A4%EB%B0%8B) | **3계층 멀티에이전트 하네스**<br>Coordinator·Orchestrator·Worker로 권한을 분리. append-only 이벤트 로그, 메시지 신뢰 수준, 되돌릴 수 없는 작업의 사람 승인을 엔진이 강제 | TypeScript · Hono<br>React · SQLite |

<table>
<tr>
<td width="52%" valign="top">
<a href="https://github.com/bullbearbull/AutomaticETL"><img src="assets/automaticetl.png" alt="AutomaticETL 웹 화면. PDF 보고서에서 뽑은 표가 쪽별로 보인다."></a>
</td>
<td valign="top">

### [AutomaticETL](https://github.com/bullbearbull/AutomaticETL)

스캔본과 한글 문서, 형식이 제각각인 엑셀을 분석 가능한 DB로 바꾸는 로컬 우선 ETL입니다.

- **파싱**: PDF·HWP/HWPX·Office 등 8개 형식의 본문과 표 추출
- **스키마 추론**: 열 유형 분류, PK·FK 탐지, DDL·ERD 생성
- **적재**: FK 위상 정렬로 순서를 정하고 DuckDB에서 시험 적재
- **검색**: SQLite FTS5와 목차 트리로 근거 원문 반환

</td>
</tr>
</table>

## 대회

| 대회 | 결과 |
| --- | --- |
| **LG Aimers 3기** 온라인 채널 제품 판매량 예측 | 본선 43팀 중 **리더보드 2위** |
| **KRX 주식 투자 알고리즘 경진대회** (팀) | 약 400팀 중 예선 26위, **본선 진출** |
| **NIA 한국어 AI 경진대회** ASR 모델 파인튜닝 | **본선 30팀** 선정 |
| **미래에셋증권 실전투자대회** 해외 1백리그 (2021) | **9위** |

## 자격

투자자산운용사 · 빅데이터분석기사 · 데이터분석준전문가(ADsP) · AFPK

## 참여한 프로젝트

- **[Stockelper](https://github.com/Stockelper-Lab)**: 가짜연구소(Pseudo-Lab) 오픈 리서치 팀 프로젝트

---

<details>
<summary><b>In English</b></summary>

Financial and time-series data analysis, DX/AX, quant.

I am building **Automatics**, four projects covering data ingestion, structuring, storage and agent automation:

- [AutomaticREST](https://github.com/bullbearbull/AutomaticREST) (early development): ingestion pipeline for financial and public APIs such as BOK ECOS, OpenDART and SEC EDGAR, with allow-listed connections, rate-limit control, resumable runs and a hash-chained audit log
- [AutomaticETL](https://github.com/bullbearbull/AutomaticETL) (beta): local-first ETL that parses 8 document formats, infers column types and PK/FK without an LLM, and generates DDL, ERDs and load plans
- [AutomaticDB](https://github.com/bullbearbull/AutomaticDB) (early development): access-control middleware for PostgreSQL with passkey login, scoped tokens, validated loads and file-level rollback
- [COW-harness](https://github.com/bullbearbull/COW-harness) (pre-release): three-tier multi-agent harness with an append-only event log, message trust levels and human approval for irreversible actions

I also took part in [Stockelper](https://github.com/Stockelper-Lab), an open research team project at Pseudo-Lab.

Certifications: Certified Investment Manager (Korea), Big Data Analysis Engineer, ADsP, AFPK.

</details>

<sub>Hancom과 한/글은 (주)한글과컴퓨터의, Microsoft·Office·Word·PowerPoint·Excel은 Microsoft Corporation의 상표 또는 등록상표입니다. AutomaticETL은 두 회사와 관계가 없으며, 지원하는 파일 형식을 설명하려고 이 이름을 씁니다.</sub>
