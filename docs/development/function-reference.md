# 최신 포트폴리오 함수 명세

상세 Args·Returns·Raises·Side Effects는 각 함수의 한국어 docstring을 기준으로 합니다. 아래는 책임과 호출 관계 요약입니다.

## 공통 문서와 PDF 출력

[index.html](../../portfolio/index.html)의 본문과 [latest.css](../../portfolio/latest.css), [latest.js](../../portfolio/latest.js)가 웹 열람과 PDF 출력의 공통 원본입니다. 경험기술서 `#experience-record`는 3개 `.summary-sheet`로 구성해 인쇄 시 3쪽으로 출력합니다. 각 프로젝트 제목은 앞부분의 실제 화면으로 연결합니다. 27개 경험 목록 `#experience-catalog`도 HTML 본문에 포함합니다. 별도의 PDF 본문 데이터나 생성 함수는 두지 않습니다.

`Chrome 인쇄 → beforeprint → preparePrint → 인쇄 CSS로 본문·모든 갤러리 출력 → PDF 저장 또는 취소 → afterprint → restoreAfterPrint`

PDF 파일 저장은 Chrome의 인쇄 기능이 맡습니다. A4·배율 100%·배경 그래픽 켜기·머리글과 바닥글 끄기·CSS 여백을 사용합니다. 아래 JavaScript 함수는 문서의 표시 상태만 준비하고 복원하며 파일을 작성하지 않습니다.

## 롯데호텔 DX 제출본

`portfolio/lotte-dx.html`은 별도 함수·스크립트가 없는 정적 문서입니다. `lotte-dx.css`의 인쇄 규칙이 10개 페이지 구간을 나누고 Chrome이 PDF를 저장합니다. URL·메일·문서 내부 이동은 기본 HTML 링크로 처리합니다. 본문을 열거나 링크를 읽는 동작에서 결과 파일을 자동 생성하지 않습니다.

## 정적 화면 탐색

소스: [latest.js](../../portfolio/latest.js)

- `initializePortfolio → handleFilterClick → applyProjectFilter`
- `대표 카드 클릭 → handleProjectLinkClick → openProject`
- `hashchange → handleHashChange → revealLinkedProject → openProject`
- `scroll / resize → handleNavigationScroll → renderNavigation → updateActiveNavigation`
- `beforeprint → preparePrint`, `afterprint → restoreAfterPrint`

| 함수 | 입력과 반환 | 역할·부작용 |
|---|---|---|
| `initializePortfolio` | 없음 → 없음 | 필터·문서 클릭·해시·스크롤·인쇄 이벤트 등록. 필수 요소가 없으면 정적 상태 유지 |
| `applyProjectFilter` | 분야·사례·버튼·상태 요소 → 없음 | 사례 `hidden`, 버튼 `aria-pressed`·선택 클래스, 표시 개수 변경 |
| `openProject` | 사례 ID·사례·버튼·상태 → 사례 요소 또는 null | 숨겨진 대상의 필터 해제와 `details.open` 설정. 미등록 ID는 무시 |
| `revealLinkedProject` | 사례·버튼·상태 요소 → 없음 | 해시 대상을 펼친 뒤 해당 위치로 이동 |
| `updateActiveNavigation` | 메뉴 링크·구간 요소 → 없음 | CSS 앵커 여백과 실제 헤더 하단 중 큰 값에 32px를 더한 진입선으로 `aria-current=location` 갱신. 전체 경험 목록에서는 상세 경험 메뉴를 유지하고 문서 하단에서는 마지막 구간 활성화 |
| `handleFilterClick` | 클릭 이벤트 → 없음 | 필터 버튼의 선택만 처리 |
| `handleProjectLinkClick` | 클릭 이벤트 → 없음 | 대표 카드 목적지를 기본 앵커 이동 전에 펼침. 같은 해시 재클릭도 지원 |
| `handleHashChange` | 없음 → 없음 | 직접 주소·뒤로가기에 맞춰 사례와 메뉴 갱신 |
| `renderNavigation` | 없음 → 없음 | 프레임 예약 상태를 초기화하고 메뉴 갱신 |
| `handleNavigationScroll` | 없음 → 없음 | 스크롤·크기 변경을 프레임당 한 번으로 묶음 |
| `preparePrint` | 없음 → 없음 | 메모리에 각 사례의 표시·접힘 상태 저장 후 사례 12개를 모두 표시하고 펼침. 중복 호출은 무시 |
| `restoreAfterPrint` | 없음 → 없음 | 인쇄 완료·취소 후 이전 표시·접힘 상태 복원, 임시 상태 해제 |

이 함수들은 파일·네트워크·저장소를 변경하지 않습니다. 필터 입력은 페이지에 정의한 버튼 값을 사용합니다. 상세 펼침은 네이티브 `details/summary`여서 JavaScript 없이도 키보드로 사용할 수 있습니다. JavaScript가 없으면 분야 도구 모음은 숨겨지고 사례 12개를 모두 탐색할 수 있습니다.

보조 화면 갤러리는 원본 PNG에 연결된 HTML 링크이며 클릭 시 새 탭으로 열립니다. 별도 갤러리 함수나 상태는 없습니다. 인쇄 CSS도 갤러리를 숨기지 않고 본문과 함께 배치합니다. `preparePrint`·`restoreAfterPrint`는 사례의 표시·접힘 상태만 보관하고 복원합니다. 팀 화면의 출처와 소스 기준은 [화면 자료 출처](../../portfolio/screen-sources.md)를 따릅니다.
