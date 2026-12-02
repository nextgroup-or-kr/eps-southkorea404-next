# South Korea EPS 4.0.4 (NEXTgroup) — 2035 NDC 61% 감축 시나리오

사단법인 넥스트(NEXTgroup)가 Energy Innovation(EI)의 **South Korea Energy Policy Simulator(EPS) 4.0.4**를
국가 온실가스 인벤토리와 에너지 통계에 맞춰 보정한 모델입니다.
넥스트 보고서 **[NEXT Electricity Outlook 2026](https://nextgroup.or.kr/ko/research/publications/74036a0d-9e3d-4f70-bf2d-c56f436f9a7f)** 의
**전력수요 전망**에 이 모델을 썼습니다.

> **English summary** — Energy Innovation's South Korea EPS 4.0.4 with additional calibration by NEXTgroup, used
> for the electricity demand outlook in *NEXT Electricity Outlook 2026*. It ships with one policy scenario
> (`61%감축 시나리오.cin`, Korea's 2035 NDC 61% reduction case). AI data centers and other mega-project
> electricity demand are **not** included; see the latest model at
> <https://energypolicy.solutions/home/southkorea/en>.

이 모델(EPS v4.0.4)에는 **AI 데이터센터(AIDC) 등 메가프로젝트에 따른 전력수요 전망이 들어 있지 않습니다.**
이를 반영한 최신 모델(EPS v4.0.7)은 EPS 웹 버전에서 확인할 수 있습니다 → <https://energypolicy.solutions/home/southkorea/en>

---

## 1. 시나리오 — 2035 NDC 61% 감축안

| | |
|---|---|
| 파일 | `61%감축 시나리오.cin` (정책 레버 값) |
| 시행 일정 | `InputData/plcy-schd/FoPITY/FoPITY-6.csv` (cin 첫 줄 `Policy Implementation Schedule Selector = 6` 이 선택) |
| 목표 | 2035년 순배출 2018년 대비 61% 감축(289.5 Mt CO₂e). EPS는 국제감축(34.0 Mt)을 다루지 않으므로 **국내 목표 323.5 Mt** 와 비교 |
| 설계 방식 | 정부의 주요 탄소감축정책안을 반영하여, 2035 NDC 부문별 배출목표에 맞도록 정책 레버 값을 정함. 탄소세는 쓰지 않음 |

**부문별 주요 정책 레버**

| 부문 | 주요 정책 (EPS 레버) |
|---|---|
| 전환 | 재생에너지 의무비율(`Renewable Portfolio Std Percentage`) · 재생 인허가·계통 비용 절감 · 발전량·건설 보조 · 신규 석탄 금지 · 석탄 조기퇴출 |
| 수송 | 무공해차 구매보조 · 무공해차 판매의무(`Additional Minimum Required ZEV Sales Percentage`, 무공해차 = BEV+수소) · 충전기 확대 · 주행거리 감축 |
| 건물 | 신축 건물 전기화 · 그린리모델링 · 에너지효율 기준 · 분산 태양광 |
| 산업 | 업종별 연료 전기화 · 수소환원제철 · 시멘트 클링커 대체 · 설비효율 · 산업 CCS 추가 포집 |
| 농축수산·폐기물 | 논물관리 · 저메탄 사료 · 식단 전환 · 제품수요 감축 · 메탄 포집·파괴 |
| 흡수원·CCUS·수소 | 산림경영·조림·복원 · 습지 복원 · 그린수소 전환 · 직접공기포집(DAC) |

**결과 요약 — 순배출 (Mt CO₂e, `Output Total CO2e Emissions`)**

| 시나리오 | 2021 | 2030 | 2035 | 2040 | 2050 |
|---|--:|--:|--:|--:|--:|
| BAU (정책 없음) | 685.2 | 578.4 | 518.0 | 510.7 | 512.0 |
| 61% 감축안 | 685.2 | 467.9 | **323.8** | 270.3 | 211.1 |

2035년 61% 감축안 순배출 323.8 Mt 는 국내 목표 323.5 Mt 와 0.1% 차이입니다.
전력수요 전망 수치는 보고서를 참고하세요.

> 위 수치는 보고서 작성 당시 **Vensim DSS 10.4** 로 계산한 값입니다. Vensim 11.x 로 돌리면 전력부문(발전 믹스)에서
> 작은 차이가 생깁니다 — 넥스트 재실행 기준 2035년 61% 감축안 순배출 322.0 Mt (−0.6%).

---

## 2. 폴더 구성

| 파일 | 내용 |
|---|---|
| `EPS.mdl` | 모델 본체 (Vensim Pro·DSS 용 텍스트 모델) |
| `EPS.vpmx` | 같은 모델의 배포판 (무료 Vensim Model Reader 로 열 수 있음) |
| `InputData/` | 입력데이터. 모델은 **csv** 를 읽고, 같은 폴더의 xlsx 는 csv 를 만드는 편집용 원본 |
| `61%감축 시나리오.cin` | 61% 감축안 정책 레버 |
| `CreateDataLoggingScript.py` | 배치 실행용 Vensim 명령 스크립트(.cmd) 생성기 (DSS 전용) |
| `OutputVarsToExport.lst` | 배치 실행 때 내보낼 출력 변수 목록 |
| `WebAppData.xlsx` | 웹 버전용 정책·그래프 설정 |
| `ReadMe.docx` · `License.txt` | EI 원본 안내문 · 라이선스(GPLv3) |

---

## 3. 실행 방법

### 3-1. Vensim 설치

EPS는 **Vensim** 에서 돌아갑니다. 지원 판: **Model Reader(무료) · Pro · DSS** (PLE·PLE Plus는 지원 안 됨).

- 처음이라면 무료 **Vensim Model Reader** 를 받으세요 → <https://vensim.com/download/>
- Windows 기준으로 설명합니다.

### 3-2. 화면에서 돌리기 (Model Reader 포함 모든 판)

1. 저장소를 내려받습니다 (`git clone` 또는 GitHub 의 **Code → Download ZIP**).
   `InputData/` 폴더가 모델 파일 옆에 그대로 있어야 합니다 — 모델이 실행할 때마다 이 폴더의 csv 를 읽습니다.
2. Vensim 에서 `EPS.vpmx` 를 엽니다 (Pro·DSS 는 `EPS.mdl` 도 가능).
3. **BAU(정책 없음)**: 툴바의 **Run Name** 칸에 이름(예: `BAU`)을 적고 **Simulate**(▶) 를 누릅니다.
4. **61% 감축안**: 시뮬레이션 설정에서 **Changes(변경 파일)** 로 `61%감축 시나리오.cin` 을 지정하고,
   Run Name 을 바꾼 뒤(예: `NDC61`) Simulate 를 누릅니다.
5. 결과는 변수를 선택해 그래프·표 도구로 보거나, 두 런을 함께 띄워 비교합니다.

> 실행 중에는 `InputData/` 의 csv 파일을 엑셀 등으로 열어 두지 마세요. 파일이 열려 있으면 모델이 읽지 못해 실행이 멈춥니다.

---

## 4. 출처·라이선스

- 원 모델: **Energy Innovation, LLC** — Energy Policy Simulator. <https://energypolicy.solutions>
- 한국 보정·시나리오: **사단법인 넥스트 (NEXTgroup)** — <https://nextgroup.or.kr>
- 라이선스: EI 원본과 같이 **GNU GPL v3** (`License.txt`).
