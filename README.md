<table><tr><td width="70%">
<sub>JANG HYEONJIN · SELECTED WORKS · 2026.12</sub>

# 화면에서 시작해,<br>업무의 흐름까지.

**장현진 | 서비스 개발 · AI · 데이터**

사용자가 다음 행동을 알 수 있는 화면을 만들고,<br>그 뒤의 API, 데이터, 검증 기준까지 연결합니다.

[PDF 포트폴리오](./portfolio/hyeonjin-portfolio.pdf) · [경험기술서](./portfolio/experience.md) · [전체 경험](./portfolio/experience-catalog.md)

[GitHub](https://github.com/KR-Nom) · [Email](mailto:jhn17577@gmail.com)

</td><td width="30%" align="center"><img src="./portfolio/assets/latest/portrait.jpg" width="210" alt="장현진 프로필 사진"></td></tr></table>

**12개 대표 사례**에 사용자 흐름과 구현 판단을, **27개 경험 묶음**에 제품·PoC·교육 실습의 넓이를 담았습니다. 원래 프로젝트와 이후 AI 코딩 도구를 활용한 확장은 구분해 기록했습니다.

## 가장 최근에 연결한 업무

### 셀장고 · 손익 제출부터 검토와 의사결정까지

전사 손익 → 조직별 제출 상태 → 계획 대비 Gap·소명 → 승인·취합 → 보고서·P&L.

파서·ERD·업무 API·프런트엔드·의사결정 Agent를 잇는 공통 영역 개발과 통합에 기여했습니다. 화면의 숫자를 기간·버전·단위·출처와 함께 연결했습니다.

[![셀장고 손익 관리 화면](./portfolio/assets/latest/pl.png)](https://github.com/shinharyeong/PL_Management_Skala)

[팀 저장소](https://github.com/shinharyeong/PL_Management_Skala) · [기여·검증 범위](./portfolio/experience.md)

| Re:Work | Rootkit |
|---|---|
| **업무 규칙·판단 근거를 복원하는 Agent** | **회사 문서 기반 업무·이메일 온보딩** |
| CSV·완성 보고서 → 계산 규칙 확인 → 담당자 질문 → 인수인계 매뉴얼 | 학습 과제 → 참고 자료 → 답안 작성 → 피드백 → 수정·재제출 |
| 담당: **기획 및 MCP 설계** | 담당: **한국어 연습 기능의 RAG 연동** |
| LangGraph · MCP · PostgreSQL · RabbitMQ | Next.js · TypeScript · FastAPI · RAG |
| [프로젝트 경험](./portfolio/experience.md) | [프로젝트 경험](./portfolio/experience.md) · [초기 공개본](https://github.com/KR-Nom/rootkit) |

Rootkit의 전체 서비스와 개인 담당 범위를 구분했습니다. 한국어 연습 기능의 RAG 연동이 본인 담당이며, 초기 공개본과 과거 검증 기록이 해당 기능 전체의 현재 완료 상태를 뜻하지는 않습니다.

## 화면으로 보는 서비스

<table>
<tr>
<td width="50%"><a href="./WebService/"><img src="./portfolio/assets/latest/howtodo.png" alt="HowToDo 협업 팀 보드"></a><br><b>HowToDo</b> · 프로필과 팀별 역할·목표를 분리하는 협업 보드</td>
<td width="50%"><a href="./LLM/order-balance/web/"><img src="./portfolio/assets/latest/order-balance.png" alt="Order Balance 발주 검토 화면"></a><br><b>Order Balance</b> · 수량 수정과 계산 확인을 거쳐 확정하는 발주</td>
</tr><tr>
<td><a href="./LLM/rag/web/"><img src="./portfolio/assets/latest/doclens.png" alt="DocLens PDF 질의응답 화면"></a><br><b>DocLens</b> · 답변 옆에서 원문 페이지와 근거를 확인</td>
<td><a href="./projects/toonvoice/"><img src="./portfolio/assets/latest/toonvoice.png" alt="ToonVoice 대사 편집과 음성 생성 화면"></a><br><b>ToonVoice</b> · OCR 대사를 편집하고 목소리와 속도를 선택</td>
</tr><tr>
<td><a href="./projects/golaba/"><img src="./portfolio/assets/latest/golaba.png" alt="GOLABA 지원사업 검토 화면"></a><br><b>GOLABA</b> · 접수·보완·승인 상태를 이어 주는 업무 화면</td>
<td><a href="./projects/honbot/"><img src="./portfolio/assets/latest/honbot.png" alt="HONBOT 강의 질문 화면"></a><br><b>HONBOT</b> · 질문한 강의 시점과 답변 근거를 연결</td>
</tr></table>

[전체 화면 중심 포트폴리오 HTML](./portfolio/index.html) · [PDF로 바로 보기](./portfolio/hyeonjin-portfolio.pdf)

## 대표 프로젝트 12

| 프로젝트 | 사용자 흐름 | 핵심 기술 |
|---|---|---|
| [셀장고](https://github.com/shinharyeong/PL_Management_Skala) | 손익 조회 → 제출·소명 → 승인·취합 | Vue · Spring Boot · Python · PostgreSQL |
| [Re:Work](./portfolio/experience.md) | 자료 등록 → 규칙·근거 확인 → 인수인계 | LangGraph · MCP · outbox · RabbitMQ |
| [Rootkit](https://github.com/KR-Nom/rootkit) | 학습 과제 → 답안 작성 → 피드백·재제출 | Next.js · TypeScript · RAG |
| [HowToDo](./WebService/) | 프로필 → 팀 참여 → 역할·목표 → 팀 보드 | Vue 3 · Node.js · SQLite |
| [Order Balance](./LLM/order-balance/web/) | 발주 초안 → 수량 조정 → 확인·확정 → CSV | FastAPI · 제약 계산 · 로컬 Qwen |
| [DocLens](./LLM/rag/web/) | PDF → 질문 → 답변·페이지 근거 → 이력 | E5 · FAISS · Qwen · SQLite |
| [ToonVoice](./projects/toonvoice/) | 이미지 → OCR 편집 → 음성 → WAV | FastAPI · macOS Vision·TTS |
| [SKALA Shop](./Spring/Online-shoppingmall/) | 상품 → 주문 → 취소 → 재고·포인트 재조회 | Spring Boot · JPA · H2 |
| [GOLABA](./projects/golaba/) | 신청 → 사전 점검 → 보완 → 담당자 승인 | FastAPI · SQLite 작업 큐 |
| [HONBOT](./projects/honbot/) | 강의 → 질문 → 시점 근거 → 복습 | FastAPI · SQLite · 로컬 Qwen |
| [CourtCast](./WebService/Court/) | 시설 검색 → 예약 링크·날씨 → 즐겨찾기 | 공공데이터 · FastAPI · SQLite |
| [RC 데이터 스튜디오](./projects/line-tracing-car/) | 이미지·조작값 → 데이터 검토 → 학습·추론 | FastAPI · TensorFlow · 세션 데이터 |

각 실행 코드의 README에서 설치·실행 방법을 확인할 수 있습니다. Re:Work는 경험기술서로 소개하며, Rootkit 링크는 초기 공개본입니다.

## 현장과 팀에서 배운 것

| 기간 | 경험 | 연결된 역량 |
|---|---|---|
| 2026.02–05 | **대신기공 · 폴란드 Płock 플랜트 QC 인턴** | Hydro Test 문서, PICS·WIR·MTC·ISO 대조, 자재·용접 추적성, Google Sheets 집계·조회 자동화 |
| 2022.03–2025.06 | **전남대학교 R.O.B LAB · 학부연구생** | 시계열·RNN/LSTM 연구, 6개월 실험실장으로 세미나·발표 양식·협업 운영 |
| 2024 | **LinkLike · 팀장** | 기업·지역 인재 연결 플랫폼의 방향 설정·역할 분담·진행 관리 |
| 2023.10–11 | **ICT 우수교육생 뉴욕 국외연수** | 글로벌 ICT 기업·스타트업 실무 세션 및 기술 교육 |

전남대학교 전기및반도체공학 학사(2018.03–2026.02). SKALA 4기 생성형 AI 서비스 개발 과정(2026.07–현재)에서 웹·데이터·AI·인프라를 함께 학습하고 있습니다.

## 수상과 문제 해결

| 시점 | 수상 | 관련 경험 |
|---|---|---|
| 2025.01 | **자유학기 성과발표회 최우수상** · 전남대학교 | 온도 감지 기반 충전 프로그램, Arduino·NFC·UART |
| 2024.09 | **대학생 무한도전 프로젝트 장려상** | LinkLike 기획·개발 및 팀 리드 |
| 2024.08 | **Deep Dive 프로젝트 우수상** | 시각장애인을 위한 웹툰 텍스트 추출·TTS |
| 2023.07 | **전남권 사회문제해결 아이디어 공모전 대상** | 폐교·유휴공간 스마트팜 분석·프로토타입·발표 |

## 전체 경험 27

[경험 목록](./portfolio/experience-catalog.md)에 Weather Flow, Local Design Studio, Re:Work PoC, RoomFit, 로봇 센서 RAG, Prompt ER, Text-to-SQL, Excel 병합, 예측 모델, PostgreSQL, MLOps, Kubernetes 등의 학습과 설계를 함께 정리했습니다. 대표 프로젝트와 겹치는 항목이 포함된 **27개 경험 묶음**이며 별도 제품 27개를 뜻하지 않습니다.

## 자료 안내

- [PDF](./portfolio/hyeonjin-portfolio.pdf): 사진·프로젝트 화면·경력·수상·대표 사례를 담은 제출용 문서
- [경험기술서](./portfolio/experience.md): 문제, 역할, 선택, 구현과 확인 범위를 담은 상세 서술
- [HTML](./portfolio/index.html): 반응형 화면 중심 소개. 저장소를 내려받아 열면 이미지도 함께 표시됩니다.
- [이전 실행 검증 기록](./portfolio/VERIFICATION-13.md): 기존 9개 서비스의 실행 근거. 이번 문서 갱신에서 프로젝트 테스트를 재실행한 것은 아닙니다.

스크린샷은 기존 실행 기록의 화면이며 데모·합성 자료를 포함합니다. 이후 AI 도구 보조 확장을 과거 팀 프로젝트 성과로 소급하지 않습니다. 코드·데이터 출처와 현재 제한은 각 프로젝트 README에 남겼습니다.
