# 팀 프로젝트 화면 자료 출처

2026년 12월 11일 확인한 화면과 소스의 출처를 기록합니다. 팀 구현 화면, 본인이 맡은 역할, 별도 후속 구현은 서로 구분합니다. 기존 실행 기록과 공개 저장소의 캡처를 이번에 새로 수행한 전체 서비스 테스트로 표현하지 않습니다.

## Re:Work

- 정식 팀 저장소: [skala-5-final/rework](https://github.com/skala-5-final/rework)
- 확인 기준: [7eac5a31226758933d3cecc8137b8d6d14f389b7](https://github.com/skala-5-final/rework/commit/7eac5a31226758933d3cecc8137b8d6d14f389b7), 2026.10.21
- 원본 위치: 해당 커밋의 `docs/images/screen/`. README의 「실행 화면」에서 각 화면과 기능을 설명합니다.
- 개인 역할: 사용자 확인 기준 **기획 및 MCP 설계**. 아래는 팀이 공개한 실제 실행 화면이며 전체 화면의 개인 구현을 뜻하지 않습니다.

| 포트폴리오 자료 | 고정된 원본 | 화면에 나타나는 흐름 |
|---|---|---|
| [대시보드](./assets/latest/rework-dashboard.png) | [dashboard.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/dashboard.png) | 원천 CSV·완성 PDF 등록, 업무 지식, 작업 목록 |
| [진행 화면](./assets/latest/rework-progress.png) | [progress.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/progress.png) | 분석 단계, 도구 호출과 계산 검증 상태 |
| [담당자 확인](./assets/latest/rework-questions.png) | [questions.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/questions.png) | 데이터로 설명되지 않는 결정에 대한 질문과 근거 |
| [결과물](./assets/latest/rework-results.png) | [results.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/results.png) | 매뉴얼·업무 규칙·검증 결과와 다음 기간 재실행 |
| [인수인계 매뉴얼](./assets/latest/rework-manual.png) | [manual.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/manual.png) | 보고서 표현과 데이터 근거, 계산 규칙 설명 |
| [로그인](./assets/latest/rework-login.png) | [login.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/login.png) | 팀 서비스의 로그인 화면 |
| [실행 추적](./assets/latest/rework-langsmith.png) | [langsmith.png](https://github.com/skala-5-final/rework/blob/7eac5a31226758933d3cecc8137b8d6d14f389b7/docs/images/screen/langsmith.png) | LangGraph·모델·MCP 도구 호출의 추적 화면 |

기존 포트폴리오의 설명용 흐름도와 실제 서비스 화면은 자료 종류가 다릅니다. 원격 저장소의 화면을 우선 사용하며, 별도 `Capstone_MCP`의 Order Balance PoC 화면으로 정식 팀 화면을 대신하지 않습니다.

## Rootkit

- 정식 팀 저장소: [skala-5-final/rootkit](https://github.com/skala-5-final/rootkit)
- 팀 소스 확인 기준: [90f94c33b68c57a506cbc8bee524c95c1fe349c3](https://github.com/skala-5-final/rootkit/commit/90f94c33b68c57a506cbc8bee524c95c1fe349c3), 2026.10.26
- 본인 기여 근거: [0fd1b82dcc0865e10e46fe8ed0c7c095e9308ac1](https://github.com/skala-5-final/rootkit/commit/0fd1b82dcc0865e10e46fe8ed0c7c095e9308ac1), 「문서 기반 문제집과 한국어 피드백 재평가 구현」
- 확인한 변경 영역: AI의 문서 검색·피드백 처리, 프런트엔드의 RAG 학습·피드백·이력 컴포넌트, RAG API 경로와 계약 문서
- 개인 역할: 사용자 확인 기준 **한국어 연습 기능의 RAG 연동**. 전체 서비스의 명칭은 업무·이메일 온보딩으로 유지합니다.

팀 저장소에 재사용할 캡처가 없어, 위 고정 커밋의 별도 복사본을 2026.12.11 로컬에서 실행하고 Chrome으로 직접 캡처했습니다. 원본 `my-new-project`는 수정하지 않았습니다. 이미지 크기는 2880×2000이며 1440×1000 CSS 픽셀의 화면입니다.

| 포트폴리오 자료 | 실행 경로 | 표시 데이터·범위 |
|---|---|---|
| [서비스 소개](./assets/latest/rootkit-landing.png) | `/` | 팀 서비스의 업무·이메일 온보딩 소개 |
| [학습 키트](./assets/latest/rootkit-kits.png) | `/kits` | 저장소 기본 시드 계정으로 로그인, 한국어·영어 선택과 3단계 학습 |
| [기본 연습](./assets/latest/rootkit-practice.png) | `/learn/0?count=3&type=choice` | 저장소에 포함된 가상 데모 문제. 실제 RAG 생성·평가 결과가 아님 |

최신 팀 코드의 프로덕션 빌드·TypeScript 검사를 통과했습니다. 별도 로컬 PostgreSQL에서 시드 로그인·사용자 확인·키트·기본 연습의 HTTP 200 응답과 브라우저 화면을 확인했습니다. 한국어 RAG STEP 1은 승인된 활성 문제집이 없어 `503 no_active_catalog`로 응답했습니다. 외부 AI 호출이나 임의 문제집 승인 없이, 실행 가능한 화면만 기록했습니다. 과거 모델 평가·회귀 검사 수치는 [경험기술서](./experience.md)의 기존 기록입니다.

## GOLABA

정식 팀 저장소는 [SKALA-group1/MSA-project-09.05.2026](https://github.com/SKALA-group1/MSA-project-09.05.2026)입니다. 아래 두 이미지는 2026.09.28 로컬 팀 Vue 소스의 사본을 실행해 확보한 원본 화면입니다. [기존 실행 기록](../MSA/portfolio-evidence/README.md)에 소스 위치, 빌드·브라우저 확인 범위가 남아 있습니다. 현재 원격 main을 새로 실행한 캡처로 바꾸어 설명하지 않습니다.

2026.12.11 확인 기준 팀 커밋은 [5a1edf953a9be2df24b970ac3d220ff8317197c9](https://github.com/SKALA-group1/MSA-project-09.05.2026/commit/5a1edf953a9be2df24b970ac3d220ff8317197c9)입니다. 로컬 원본의 두 Vue 뷰와 원격 소스의 Git blob이 일치함을 확인했습니다. `LandingView.vue`는 `70d099ff9cf43251cfb40e685a46ca4e6d6eaa2c`, `ScreeningView.vue`는 `715f4795286dc7f96d4804aad10a45d07b619b34`입니다. 이는 뷰 소스의 일치 확인이며, 캡처 당시와 현재 전체 실행 환경이 같다는 뜻은 아닙니다.

| 포트폴리오 자료 | 보존된 원본 | 원본 뷰와 확인 범위 |
|---|---|---|
| [원본 랜딩 화면](./assets/latest/golaba-main.png) | [golaba-main.png](../MSA/portfolio-evidence/golaba-main.png) | `LandingView.vue`. 지원사업 카드, 서비스 소개, 이용 방법. 1440×1200 |
| [원본 심사 화면](./assets/latest/golaba-screening.png) | [golaba-screening.png](../MSA/portfolio-evidence/golaba-screening.png) | `ScreeningView.vue`. 신청 → 이벤트 발행 → AI 검수 → 결과 반영의 UI 시안. 1440×1100 |

두 원본 캡처가 공개 포트폴리오에 들어온 기준 커밋은 [11471fd5f88105acf6dfe423debee140e928c118](https://github.com/KR-Nom/my-new-project-portfolio/commit/11471fd5f88105acf6dfe423debee140e928c118)입니다. 원본 팀 소스의 캡처 당시 Git 커밋은 기존 실행 기록에 별도로 남아 있지 않습니다.

심사 화면은 로컬 UI 미리보기 역할값으로 열었고, 화면의 수치·목록에는 자리표시자가 포함됩니다. 실제 인증·심사 API·DB 전체 연결을 검증한 화면이 아닙니다. 랜딩의 사업 이미지·금액·문구도 현재 모집 정보로 보장하지 않습니다.

기존 [golaba.png](./assets/latest/golaba.png)와 [projects/golaba](../projects/golaba/)는 신청 저장·보완·검토 상태를 연결한 별도 후속 실행본입니다. 팀 원본 UI와 후속 실행본을 같은 시점의 동일 구현으로 설명하지 않습니다.
