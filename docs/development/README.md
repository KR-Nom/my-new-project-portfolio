# 포트폴리오 개발 안내

최신 소개 화면은 `portfolio/index.html`, `portfolio/latest.css`, `portfolio/latest.js`입니다. 원래 서비스 소스와 분리된 정적 페이지이며 외부 API나 서버 없이 이미지·본문을 표시합니다.

PDF는 `portfolio/build_latest.py`에 정리한 사례·레이아웃과 `portfolio/assets/latest/` 이미지로 생성합니다. 편집 근거는 `portfolio/experience.md`와 `portfolio/experience-catalog.md`이며, Markdown 변경이 PDF에 자동 동기화되지는 않습니다. 문구 수정 시 스크립트의 사례 데이터도 함께 맞춥니다.

생성 명령과 파일 용도는 [사용 안내](../../portfolio/README.md), 호출 관계와 함수 명세는 [함수 명세서](./function-reference.md)에 있습니다. import나 경로 조회는 산출물을 생성하지 않으며, PDF 생성은 명령행에서 실행한 경우에만 수행합니다.

## 검증 범위

2026.12 갱신에서는 PDF 17쪽 렌더링, 한글·이미지·배치, 공개 문서 링크와 수상·역할 일치 여부를 확인했습니다. JavaScript는 문법을 검사했습니다. Chrome 자동화 연결 오류로 최신 HTML의 브라우저 시각 검토와 상호작용 검사는 완료하지 못했습니다.

기존 프로젝트의 테스트·성능 수치는 과거 실행 기록이며 이번 편집에서 해당 제품의 테스트를 재실행하지 않았습니다. 검토용 렌더 PNG와 개인 원본 이력서는 저장소 공개 파일에 포함하지 않습니다.
