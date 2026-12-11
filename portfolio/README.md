# 포트폴리오 사용 안내

2026.12 최신 포트폴리오는 화면 중심 소개와 경험기술서를 함께 제공합니다.

| 파일 | 용도 |
|---|---|
| [hyeonjin-portfolio.pdf](./hyeonjin-portfolio.pdf) | 사진·프로젝트 화면·경력·수상을 담은 제출용 PDF |
| [index.html](./index.html) | 반응형 소개. 같은 폴더의 CSS·JS·assets와 함께 사용 |
| [experience.md](./experience.md) | 12개 대표 사례의 문제·개인 역할·구현·확인 범위 |
| [experience-catalog.md](./experience-catalog.md) | 제품·PoC·학습을 구분한 27개 경험 묶음 |
| [profile-evidence.md](./profile-evidence.md) | 사용자 확인 이력과 수상명 |
| [build_latest.py](./build_latest.py) | 최신 PDF 생성 스크립트 |

## 열기와 편집

저장소를 내려받은 뒤 `portfolio/index.html`을 브라우저에서 엽니다. GitHub 파일 보기에서는 HTML 코드가 표시되므로 바로 읽을 문서는 PDF와 README를 이용하세요.

HTML은 `index.html`, `latest.css`, `latest.js`에서 편집합니다. PDF는 `experience.md`를 근거로 정리한 `build_latest.py`의 사례 데이터·레이아웃을 사용합니다. Markdown 수정이 자동 반영되지는 않으므로 두 파일을 함께 갱신합니다. 재생성에는 Python ReportLab·Pillow와 한글 TrueType 글꼴이 필요합니다.

```sh
python3 -B portfolio/build_latest.py --font-regular /path/to/NanumGothic-Regular.ttf --font-bold /path/to/NanumGothic-Bold.ttf
```

스크립트는 `portfolio/hyeonjin-portfolio.pdf`만 생성·덮어씁니다. 원본 자료와 실행 프로젝트는 변경하지 않습니다.

## 자료 기준

자유학기 성과발표회는 **최우수상**입니다. Rootkit은 **업무·이메일 온보딩 서비스**이며 개인 담당은 **한국어 연습 기능의 RAG 연동**, Re:Work의 개인 담당은 **기획 및 MCP 설계**입니다. 초기 공개본·과거 검증과 최신 설명의 범위는 경험기술서에 구분했습니다.

기존 `build.mjs`, `content.mjs`, `additions/`와 Figma 문서는 이전 디자인 작업 자료이며 최신 HTML의 생성 경로가 아닙니다. `VERIFICATION-13.md`는 이전 9개 서비스의 실행 기록입니다.

개발 구조와 함수 호출 관계는 [개발 안내](../docs/development/README.md)에 정리했습니다.

## 화면의 읽기 순서

소개 → 대표 작업 3개 미리보기 → 관심 분야별 상세 → 경력·수상 → 자료 다운로드·연락 순서입니다. 셀장고·HowToDo·DocLens는 처음부터 펼쳐 보여 주고 다른 사례는 제목 아래에서 열 수 있습니다. 대표 카드로 이동하면 필터와 접힘 상태도 함께 해제합니다.

단순한 정보 배치를 바탕으로 큰 타이포, 선명한 윤곽선, 반투명 헤더, 표지의 은은한 오로라 색을 사용합니다. 동작 줄이기 설정을 따르며, 브라우저 인쇄 시 전체 사례를 펼치고 인쇄 후 사용자가 보던 상태를 복원합니다.
