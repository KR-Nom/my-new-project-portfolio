# 포트폴리오 사용 안내

**롯데호텔 DX 제출본:** [10쪽 PDF](./hyeonjin-lotte-dx.pdf) · [동일 본문 HTML](./lotte-dx.html). 직무 연결 → 선정 프로젝트 4개 → 인프라 학습 → 경력·수상 → 호텔 업무 적용 제안 → 추가 프로젝트 URL 순서입니다. 전체 포트폴리오와 역할·검증 근거를 공유하며, 추가 경험은 GitHub로 이어집니다.

포트폴리오의 제출 원본은 [index.html](./index.html) 한 문서입니다. 대표 프로젝트와 실제 화면, 경력·수상, 경험기술서, 27개 경험 목록을 본문에 함께 담습니다. PDF도 이 문서를 Chrome에서 인쇄해 만듭니다. 현재 제출본은 A4 30쪽이며 12개 대표 사례·모든 화면 갤러리·경력·수상·3쪽 경험기술서·27개 경험 목록을 포함합니다. 경험기술서는 PDF 20–22쪽에 있습니다.

| 파일 | 용도 |
|---|---|
| [lotte-dx.html](./lotte-dx.html) | 롯데호텔 DX 10쪽 제출본의 공통 본문 |
| [lotte-dx.css](./lotte-dx.css) | 브라운·골드·아이보리 색상, 반응형 화면과 10쪽 인쇄 배치 |
| [hyeonjin-lotte-dx.pdf](./hyeonjin-lotte-dx.pdf) | 롯데호텔 DX 제출 PDF |
| [index.html](./index.html) | 웹 열람과 PDF 인쇄의 공통 본문. 같은 폴더의 CSS·JS·assets와 함께 사용 |
| [latest.css](./latest.css) | 반응형 화면과 A4 인쇄 배치 |
| [latest.js](./latest.js) | 분야 필터·바로가기·현재 메뉴·인쇄 전후 상태 처리 |
| [hyeonjin-portfolio.pdf](./hyeonjin-portfolio.pdf) | 같은 HTML 본문과 이미지 갤러리를 인쇄한 제출용 PDF |
| [experience.md](./experience.md) | HTML·PDF의 3쪽 경험기술서와 같은 요약 본문 |
| [experience-catalog.md](./experience-catalog.md) | 27개 경험 목록의 편집 근거·참고 기록 |
| [profile-evidence.md](./profile-evidence.md) | 사용자 확인 이력과 수상명 |
| [screen-sources.md](./screen-sources.md) | 팀 프로젝트 화면별 출처·소스 기준·표시 범위 |

## 열기와 편집

저장소를 내려받은 뒤 `portfolio/index.html`을 브라우저에서 엽니다. GitHub 파일 보기에서는 HTML 코드가 표시되므로 바로 읽을 문서는 PDF와 README를 이용하세요.

본문은 `index.html`에서, 배치와 동작은 `latest.css`, `latest.js`에서 편집합니다. `#experience-record`는 현장·연구·리더십, 주요 프로젝트의 개인 기여, 프론트엔드·서비스 구현 경험의 3쪽 요약입니다. 이어지는 `#experience-catalog`에 27개 경험 목록을 포함합니다. 열람자가 외부 Markdown을 내려받지 않아도 본문 안에서 이어서 읽을 수 있습니다.

참고 Markdown은 HTML에 자동 동기화되지 않습니다. 사실이나 개인 역할을 수정할 때 제출 원본의 해당 본문과 참고 기록을 함께 맞추고 PDF를 다시 인쇄합니다. 화면 출처나 역할이 바뀌면 [화면 자료 출처](./screen-sources.md)도 갱신합니다.

## PDF 저장

1. Chrome에서 `portfolio/index.html`을 열고 이미지가 표시되는지 확인합니다.
2. 인쇄에서 대상을 **PDF로 저장**, 용지를 **A4**, 배율을 **100%**로 설정합니다.
3. **배경 그래픽을 켜고 머리글·바닥글을 끕니다.** 여백은 `latest.css`의 `@page` 설정을 따르도록 사용자 지정 여백으로 덮어쓰지 않습니다.
4. 미리보기에서 대표 사례 12개, 모든 이미지 갤러리, 경험기술서와 27개 경험 목록을 확인한 뒤 `portfolio/hyeonjin-portfolio.pdf`로 저장합니다.

인쇄 전에는 필터와 관계없이 사례 12개를 모두 펼치고, 인쇄 완료나 취소 후에는 기존 필터·접힘 상태로 돌아갑니다. 이미지 갤러리도 PDF에 포함됩니다. 내용은 같고 화면 크기와 종이에 맞춰 배치만 달라집니다.

롯데호텔 제출본은 `lotte-dx.html`을 같은 인쇄 설정으로 열어 `hyeonjin-lotte-dx.pdf`로 저장합니다. 10개 `.page` 구간이 각각 한 쪽에 들어가야 하며 출력 후 쪽 수와 URL을 확인합니다. 별도 JavaScript나 PDF 전용 본문 데이터는 없습니다.

## 자료 기준

자유학기 성과발표회는 **최우수상**입니다. Rootkit은 **업무·이메일 온보딩 서비스**이며 개인 담당은 **한국어 연습 기능의 RAG 연동**, Re:Work의 개인 담당은 **기획 및 MCP 설계**입니다. 초기 공개본·과거 검증과 최신 설명의 범위는 경험기술서에 구분했습니다.

팀 프로젝트 화면은 다음 기준으로 구성합니다. 실행 화면은 서비스 전체를 보여 주며, 보이는 모든 기능을 본인이 단독 구현했다는 뜻은 아닙니다.

| 프로젝트 | 화면 구성과 출처 |
|---|---|
| Re:Work | [정식 팀 저장소](https://github.com/skala-5-final/rework)의 공개 실행 화면 7장. 등록·분석 진행·담당자 질문·결과·매뉴얼 등의 흐름 |
| Rootkit | [정식 팀 저장소](https://github.com/skala-5-final/rootkit)의 최신 main 소스를 별도 로컬 환경에서 실행하는 화면 3장. 구체적인 소스 기준과 표시 데이터는 출처 문서에서 관리 |
| GOLABA | [정식 팀 저장소](https://github.com/SKALA-group1/MSA-project-09.05.2026)와 일치하는 원본 Vue 화면 2장, 별도 후속 실행본 화면 1장. 원본 UI와 후속 기능을 구분 |

기존 `build.mjs`, `content.mjs`, `additions/`와 Figma 문서는 이전 디자인 작업 자료이며 최신 HTML의 생성 경로가 아닙니다. `VERIFICATION-13.md`는 이전 9개 서비스의 실행 기록입니다.

개발 구조와 함수 호출 관계는 [개발 안내](../docs/development/README.md)에 정리했습니다.

## 화면의 읽기 순서

소개 → 대표 작업 3개 미리보기 → 관심 분야별 상세 → 경력·수상 → 경험기술서 3쪽 → 27개 경험 목록 → PDF·연락 순서입니다. 셀장고·HowToDo·DocLens는 처음부터 펼쳐 보여 주고 다른 사례는 제목 아래에서 열 수 있습니다. 대표 카드로 이동하면 필터와 접힘 상태도 함께 해제합니다.

단순한 정보 배치를 바탕으로 큰 타이포, 선명한 윤곽선, 반투명 헤더, 표지의 은은한 오로라 색을 사용합니다. 동작 줄이기 설정을 따르며, HTML의 갤러리 이미지를 누르면 원본 PNG가 새 탭에서 열립니다.
