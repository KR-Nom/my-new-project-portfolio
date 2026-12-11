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
| `project_page` | Canvas·사례 dict·번호 → 없음 | 화면 또는 다이어그램, 사용자 흐름, 역할·판단·결과·근거 링크. `draw_image` 또는 `draw_diagram`, `draw_flow` 호출 |
| `awards_page` | Canvas → 없음 | 프로젝트와 연결된 수상 4건 표시 |
| `catalog_page` | Canvas → 없음 | 분야별 경험 27개 목록과 상세 자료 링크 |
| `closing_page` | Canvas → 없음 | 개발 기준·연락처·공개 자료 링크 |
| `paragraph` | Canvas·본문·배치·서식 → 실제 높이 | 한글 문단 배치. 최대 높이나 페이지 경계 초과 시 `ValueError` |
| `box` | Canvas·위치·크기·색 → 없음 | 배경 도형. PDF 페이지에만 기록 |
| `linked_text` | Canvas·본문·URL·배치 → 없음 | `paragraph`와 PDF 링크 주석 연결 |
| `page_base` | Canvas·쪽 번호·구분·테마 → 없음 | 배경·머리말·꼬리말 공통 표시 |
| `draw_image` | Canvas·파일명·배치 → 없음 | `assets/latest` 이미지를 비율 유지해 포함. 원본 변경 없음 |
| `draw_flow` | Canvas·단계 목록·위치 → 없음 | 동일 너비 단계 카드·연결 표시. 텍스트 높이 검사 |
| `draw_diagram` | Canvas·프로젝트 구분·영역 → 없음 | Re:Work·Rootkit의 설명용 흐름도. 실제 화면과 구분 |

이미지·폰트 누락은 파일 관련 예외, 문단 범위 초과는 `ValueError`로 중단됩니다. `main`의 인자 오류는 `SystemExit`입니다. 파일 생성은 `build_pdf`에서 명시적으로 실행하며 원본 자료·환경·캐시는 작성하지 않습니다.

## 정적 화면 필터

소스: [latest.js](../../portfolio/latest.js)

`initializePortfolio → 이벤트 등록 → handleFilterClick → applyProjectFilter`

`hashchange → handleHashChange → revealLinkedProject → 필요한 경우 applyProjectFilter`

| 함수 | 입력과 반환 | 역할·부작용 |
|---|---|---|
| `initializePortfolio` | 없음 → 없음 | 필수 요소가 있으면 클릭·해시 이벤트 등록 후 도구 모음 표시. 없으면 종료 |
| `applyProjectFilter` | 분야·사례·버튼·상태 요소 → 없음 | 사례 `hidden`, 버튼 `aria-pressed`·선택 클래스, 표시 개수 변경 |
| `revealLinkedProject` | 사례·버튼·상태 요소 → 없음 | 직접 연결한 사례가 숨겨져 있으면 전체 필터로 복원하고 스크롤 |
| `handleFilterClick` | 클릭 이벤트 → 없음 | 필터 버튼 클릭만 처리. 도구 모음 밖 요소는 무시 |
| `handleHashChange` | 없음 → 없음 | 해시 이동 시 사례 표시 확인 |

이 함수들은 파일·네트워크·저장소를 변경하지 않습니다. JavaScript를 사용할 수 없으면 도구 모음은 숨겨지고 전체 사례가 그대로 표시됩니다. 입력은 페이지가 정의한 버튼과 사례 요소를 사용합니다.
