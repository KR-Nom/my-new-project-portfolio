# 최신 포트폴리오 함수 명세

상세 Args·Returns·Raises·Side Effects는 각 함수의 한국어 docstring을 기준으로 합니다. 아래는 책임과 호출 관계 요약입니다.

## PDF 생성

소스: [build_latest.py](../../portfolio/build_latest.py)

`main → build_pdf → 표지·경력·프로젝트 12쪽·수상·경험 목록·마지막 페이지 → canvas.save`

| 함수 | 입력과 반환 | 역할·호출 관계 |
|---|---|---|
| `main` | CLI 폰트 경로 2개 → 반환 없음 | 인자 확인 후 `build_pdf` 호출, 생성 경로 콘솔 출력 |
| `build_pdf` | regular·bold TrueType 경로 → PDF 경로 | 폰트·이미지 존재 확인, 등록, 17쪽 생성. 같은 폴더 PDF 한 파일만 생성·덮어쓰기 |
| `cover_page` | Canvas → 없음 | 사진·소개·대표 화면 표지. `page_base`, `paragraph`, `draw_image`, `linked_text`, `box` 이용 |
| `career_page` | Canvas → 없음 | 경력·학력·교육 소개. 공통 배경과 문단·도형 이용 |
| `project_page` | Canvas·사례 dict·번호 → 없음 | 사례의 대표 `image`와 선택 `caption`, 사용자 흐름, 역할·판단·결과·근거 링크. `draw_image`, `draw_flow` 호출 |
| `awards_page` | Canvas → 없음 | 프로젝트와 연결된 수상 4건 표시 |
| `catalog_page` | Canvas → 없음 | 분야별 경험 27개 목록과 상세 자료 링크 |
| `closing_page` | Canvas → 없음 | 개발 기준·연락처·공개 자료 링크 |
| `paragraph` | Canvas·본문·배치·서식 → 실제 높이 | 한글 문단 배치. 최대 높이나 페이지 경계 초과 시 `ValueError` |
| `box` | Canvas·위치·크기·색 → 없음 | 배경 도형. PDF 페이지에만 기록 |
| `linked_text` | Canvas·본문·URL·배치 → 없음 | `paragraph`와 PDF 링크 주석 연결 |
| `page_base` | Canvas·쪽 번호·구분·테마 → 없음 | 배경·머리말·꼬리말 공통 표시 |
| `draw_image` | Canvas·파일명·배치 → 없음 | `assets/latest` 이미지를 비율 유지해 포함. 원본 변경 없음 |
| `draw_flow` | Canvas·단계 목록·위치 → 없음 | 동일 너비 단계 카드·연결 표시. 텍스트 높이 검사 |

이미지·폰트 누락은 파일 관련 예외, 문단 범위 초과는 `ValueError`로 중단됩니다. `main`의 인자 오류는 `SystemExit`입니다. 파일 생성은 `build_pdf`에서 명시적으로 실행하며 원본 자료·환경·캐시는 작성하지 않습니다.

모든 사례의 대표 화면은 이미지 경로로 지정합니다. 팀 화면의 출처와 소스 기준은 [화면 자료 출처](../../portfolio/screen-sources.md)를 따르며, `draw_diagram`을 통한 프로젝트별 그림 생성은 사용하지 않습니다. 보조 갤러리 전체를 PDF에 반복 삽입하지 않아 17쪽 구성을 유지합니다.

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
| `updateActiveNavigation` | 메뉴 링크·구간 요소 → 없음 | CSS 앵커 여백과 실제 헤더 하단 중 큰 값에 32px를 더한 진입선으로 `aria-current=location` 갱신. 문서 하단에서는 마지막 구간 활성화 |
| `handleFilterClick` | 클릭 이벤트 → 없음 | 필터 버튼의 선택만 처리 |
| `handleProjectLinkClick` | 클릭 이벤트 → 없음 | 대표 카드 목적지를 기본 앵커 이동 전에 펼침. 같은 해시 재클릭도 지원 |
| `handleHashChange` | 없음 → 없음 | 직접 주소·뒤로가기에 맞춰 사례와 메뉴 갱신 |
| `renderNavigation` | 없음 → 없음 | 프레임 예약 상태를 초기화하고 메뉴 갱신 |
| `handleNavigationScroll` | 없음 → 없음 | 스크롤·크기 변경을 프레임당 한 번으로 묶음 |
| `preparePrint` | 없음 → 없음 | 메모리에 각 사례의 표시·접힘 상태 저장 후 전체 표시. 중복 호출은 무시 |
| `restoreAfterPrint` | 없음 → 없음 | 인쇄 완료·취소 후 이전 표시·접힘 상태 복원, 임시 상태 해제 |

이 함수들은 파일·네트워크·저장소를 변경하지 않습니다. 필터 입력은 페이지에 정의한 버튼 값을 사용합니다. 상세 펼침은 네이티브 `details/summary`여서 JavaScript 없이도 키보드로 사용할 수 있습니다. JavaScript가 없으면 분야 도구 모음은 숨겨지고 사례 12개를 모두 탐색할 수 있습니다.

보조 화면 갤러리는 원본 PNG에 연결된 HTML 링크이며, 클릭 시 새 탭으로 열립니다. 별도 갤러리 함수나 상태는 없습니다. 인쇄할 때 보조 갤러리를 숨기는 처리는 CSS가 맡고, `preparePrint`·`restoreAfterPrint`는 기존처럼 사례의 표시·접힘 상태만 보관하고 복원합니다.
