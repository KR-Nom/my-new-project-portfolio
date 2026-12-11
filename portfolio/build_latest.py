"""최신 포트폴리오 자료로 A4 PDF 한 파일을 생성하는 편집 스크립트.

입력은 같은 디렉터리의 공개 화면 이미지이며 폰트는 실행 인자로 받습니다.
원본 자료를 변경하지 않고 ``hyeonjin-portfolio.pdf``만 생성·갱신합니다.
"""

from __future__ import annotations

import argparse
from html import escape
from pathlib import Path
from typing import Any
from urllib.parse import quote

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "latest"
WIDTH, HEIGHT = A4
MARGIN = 36.0
CONTENT = WIDTH - 2 * MARGIN
IVORY = colors.HexColor("#F7F5EF")
NAVY = colors.HexColor("#15283F")
BLUE = colors.HexColor("#3269DA")
CORAL = colors.HexColor("#E57864")
INK = colors.HexColor("#25374B")
MUTED = colors.HexColor("#647385")
LINE = colors.HexColor("#DCDDD8")
PALE = colors.HexColor("#EBF0F7")
WHITE = colors.white
REPO = "https://github.com/KR-Nom/my-new-project-portfolio"


PROJECTS: list[dict[str, Any]] = [
    {
        "title": "셀장고", "subtitle": "손익 현황에서 제출·검토·의사결정까지",
        "type": "SKALA 팀 프로젝트 · 2026.11-12", "stack": "Vue · Spring Boot · Python · PostgreSQL · AI Agent",
        "image": "pl.png", "flow": ["전사 손익", "제출·검토", "Gap·소명", "승인·보고서"],
        "problem": "숫자의 버전과 차이 사유가 흩어지면 담당자는 현재 상태와 다음 조치를 함께 확인하기 어렵습니다.",
        "role": "파서·ERD·업무 API·프런트엔드·의사결정 Agent를 잇는 공통 영역 개발과 통합에 기여했습니다.",
        "decision": "금액·단위·기간·조직의 계약을 맞추고 값·수식·출처를 보존했습니다. 미확정 항목은 정상 값과 다른 상태로 남겼습니다.",
        "result": "기존 기록: 원본 1,377개·금액 셀 4,657,338개 대조. 별도 복원 기록은 44개 테이블·135,065행입니다.",
        "scope": "팀 단위 통합 기록이며 수치 대조·업무 승인·운영 배포는 각각 다른 검증 범위입니다.",
        "url": "https://github.com/shinharyeong/PL_Management_Skala",
    },
    {
        "title": "Re:Work", "subtitle": "결과물에 남지 않은 업무 규칙과 판단 근거를 복원",
        "type": "업무 역설계 Agent · 2026.10 개발 기록", "stack": "FastAPI · LangGraph · MCP · PostgreSQL · RabbitMQ",
        "diagram": "rework", "flow": ["CSV·PDF 등록", "규칙·근거 분석", "담당자 확인", "매뉴얼·초안"],
        "problem": "완성 보고서와 원천 자료만으로는 다음 담당자가 계산 과정과 예외 판단을 다시 조사해야 합니다.",
        "role": "기획 및 MCP 설계를 담당했습니다. 업무 목표와 도구의 책임 경계를 연결했습니다.",
        "decision": "프로젝트는 API·큐·Worker·업무/검색 MCP를 분리합니다. outbox·실행 임대·중복 방지·체크포인트를 연결합니다.",
        "result": "기존 사례: 계산 슬롯 16/16 재현, 확인 질문 18개에서 6-9개로 정리, 장애 주입 후 재시도·재개 기록.",
        "scope": "프로젝트의 로컬 개발 사례입니다. 전체 구현을 개인 단독 성과로 환산하거나 일반 성능으로 확대하지 않습니다.",
        "path": "portfolio/experience.md",
    },
    {
        "title": "Rootkit", "subtitle": "업무·이메일 온보딩 속 한국어 연습 기능의 RAG 연동",
        "type": "온보딩·학습 서비스 · 담당: 한국어 연습 기능 RAG 연동", "stack": "Next.js · TypeScript · FastAPI · PostgreSQL · RAG",
        "diagram": "rootkit", "flow": ["연습 맥락", "자료 검색", "근거 연결", "학습·피드백"],
        "problem": "학습자는 글쓰기 피드백과 참고 자료의 근거가 연결돼야 어떤 표현을 왜 고칠지 이해할 수 있습니다.",
        "role": "전체 서비스는 업무·이메일 온보딩입니다. 그 안에서 맡은 부분은 한국어 연습 기능의 RAG 연동입니다.",
        "decision": "이전 구현은 문제 기준 스냅샷·요청 재사용·평가 검토를 분리했습니다. 개인 담당 기능과 서비스 전체를 구분합니다.",
        "result": "이전 구현 기록: Python 76개·웹 회귀 24개·HTTP 경계 12개 검사, 실제 모델 답안 7개 사례 등.",
        "scope": "위 수치는 2026.10의 이전 구현 기록입니다. 개인 담당 한국어 연습 기능의 최신 검증 완료를 뜻하지 않습니다.",
        "url": "https://github.com/KR-Nom/rootkit",
    },
    {
        "title": "HowToDo", "subtitle": "팀마다 다른 나의 역할을 보여 주는 협업 프로필",
        "type": "기존 Vue·MSW 경험 + 후속 웹 확장", "stack": "Vue 3 · Node.js · SQLite · 쿠키 세션 · 팀 권한",
        "image": "howtodo.png", "flow": ["프로필 작성", "팀 생성·참여", "역할·목표", "팀 보드·공개범위"],
        "problem": "공통 프로필과 팀마다 달라지는 역할·목표를 섞으면 수정과 공유가 어려워집니다.",
        "role": "기존 화면·OpenAPI·DBML을 바탕으로 API와 저장 구조를 확장한 포트폴리오 구현입니다.",
        "decision": "프로필과 팀별 역할의 수정 맥락을 나누고 세션·권한·Origin 검사·트랜잭션을 실제 저장에 연결했습니다.",
        "result": "기존 HTTP·SQLite 검사 12개. 브라우저 저장과 DB 일치, 서버 재시작 후 지속성 기록이 있습니다.",
        "scope": "초기 Mock과 후속 서버 확장은 별도 단계이며 로컬 포트폴리오 검증 범위입니다.",
        "path": "WebService/README.md",
    },
    {
        "title": "Order Balance", "subtitle": "AI 초안을 사람이 검토하고 확정하는 발주 화면",
        "type": "에이전트 학습 + 후속 웹 검토 도구", "stack": "웹 UI · FastAPI · SQLite · 제약 기반 계산 · Qwen",
        "image": "order-balance.png", "flow": ["재고·예산", "발주 초안", "수량 수정·비교", "확정·CSV"],
        "problem": "발주량은 재고·판매·예산과 주문 단위가 함께 맞아야 사용자가 확정할 수 있습니다.",
        "role": "학습 에이전트 자료를 웹 검토 흐름과 실제 저장 구조로 확장한 구현입니다.",
        "decision": "숫자 계산과 AI 설명을 분리했습니다. 예산·최소/최대 수량·주문 배수를 검사하고 확정 이후 변경을 제한합니다.",
        "result": "기존 계산·제약·확정·CSV 검사 7개와 브라우저 수정·저장·재조회, 실제 로컬 AI 설명 대조 기록.",
        "scope": "학습 자료의 비용 절감률은 가정 시나리오이며 실제 구매 절감 실적과 구분합니다.",
        "path": "LLM/order-balance/web/README.md",
    },
    {
        "title": "DocLens", "subtitle": "답변과 PDF의 어느 페이지인지 함께 확인",
        "type": "RAG 실습 + 후속 문서 QA 웹 앱", "stack": "웹 UI · FastAPI · E5 · FAISS · Qwen · SQLite",
        "image": "doclens.png", "flow": ["PDF 등록", "질문·검색", "답변·출처", "원문·이력"],
        "problem": "문서 답변을 받았을 때 원문 어느 페이지에서 나온 내용인지 확인할 수 있어야 합니다.",
        "role": "기존 RAG 학습에 웹 UI와 실제 모델·문서·질의 저장을 연결한 후속 확장입니다.",
        "decision": "추출·청크·임베딩·검색·생성을 연결하고 답변 옆에 페이지 근거와 원문 탐색 경로를 배치했습니다.",
        "result": "기존 입력·청크 검사 4개. 48페이지 PDF의 검색·답변·원문 대조, DB·재시작·다운로드 기록.",
        "scope": "한 문서와 질의 사례의 확인 범위이며 대규모 문서 정확도 평가로 일반화하지 않습니다.",
        "path": "LLM/rag/web/README.md",
    },
    {
        "title": "ToonVoice", "subtitle": "웹툰의 텍스트를 편집 가능한 음성 안내로 연결",
        "type": "접근성 프로젝트 경험 + 후속 로컬 확장", "stack": "웹 UI · FastAPI · SQLite · macOS OCR·음성 엔진",
        "image": "toonvoice.png", "flow": ["이미지·OCR", "대사·인물 편집", "목소리·속도", "WAV 재생·출력"],
        "problem": "이미지 콘텐츠를 듣기 위해 읽는 순서·인물·목소리를 사람이 확인하고 수정할 수 있어야 합니다.",
        "role": "2024.08 웹툰 텍스트 추출·TTS 프로젝트 우수상 경험을 바탕으로 만든 별도 후속 웹 도구입니다.",
        "decision": "자동 추출 → 사람 편집 → 음성 생성의 단계를 두고 웹 UI·OCR·음성 엔진·WAV·파형을 연결했습니다.",
        "result": "후속 구현의 기존 macOS OCR·음성 통합 검사 2개와 브라우저 편집·WAV 생성·재조회 기록.",
        "scope": "후속 확장의 구현·검증을 수상 당시 성과와 구분합니다. OCR·음성은 macOS 실행 환경을 사용합니다.",
        "path": "projects/toonvoice/README.md",
    },
    {
        "title": "SKALA Shop", "subtitle": "주문·취소 화면과 재고·포인트를 같은 상태로",
        "type": "Spring 학습 서비스 + 후속 UI·지속성 확장", "stack": "HTML·JavaScript · Spring Boot · JPA · H2 파일 DB",
        "image": "shop.png", "flow": ["상품·수량", "포인트 주문", "주문 취소", "재고·잔액 조회"],
        "problem": "주문·취소가 화면에 반영돼도 재고나 포인트가 다르면 사용자는 처리 결과를 신뢰할 수 없습니다.",
        "role": "Spring REST·JPA 학습 흐름에 파일 DB 지속성, 비밀번호 해시와 화면 동기화를 연결했습니다.",
        "decision": "API 응답을 받는 시점과 실제 저장된 상태를 다시 조회하는 시점을 함께 확인했습니다.",
        "result": "기존 Gradle 검사 18개와 HTTP·파일 DB·재시작 검사 7개, 브라우저 주문·취소 기록.",
        "scope": "포인트 기반 로컬 쇼핑 서비스이며 상용 결제 연동 범위와 구분합니다.",
        "path": "Spring/Online-shoppingmall/README.md",
    },
    {
        "title": "GOLABA", "subtitle": "신청자의 접수와 담당자의 검토를 분리한 흐름",
        "type": "기존 MSA 경험 + 후속 실행 데모", "stack": "웹 UI · FastAPI · SQLite 작업 큐",
        "image": "golaba.png", "flow": ["공고·신청", "사전 점검", "보완 제출", "담당자 승인"],
        "problem": "접수 완료와 승인 완료는 다른 상태입니다. 재제출과 재시작 이후에도 진행 상태가 이어져야 합니다.",
        "role": "기존 백엔드 경계·이벤트·데이터 계약 검토 경험을 바탕으로 별도 로컬 실행본을 구성했습니다.",
        "decision": "신청자·담당자 역할과 제출 차수를 나누고 작업 임대·중복 방지·권한·처리 상태 저장을 연결했습니다.",
        "result": "기존 API·DB 통합 검사 8개와 접수→보완→승인, 큐 복구·권한·모바일 배치 기록.",
        "scope": "합성 자료·규칙 점검·SQLite 큐를 사용합니다. 원래 MSA의 Kafka·서비스별 DB 설계와 별개입니다.",
        "path": "projects/golaba/README.md",
    },
    {
        "title": "HONBOT", "subtitle": "질문한 강의 시점과 답변 근거를 함께 기록",
        "type": "기존 영상 챗봇 경험 + 후속 로컬 확장", "stack": "웹 UI · FastAPI · SQLite · 로컬 Qwen",
        "image": "honbot.png", "flow": ["강의 재생", "현재 시점 질문", "근거·AI 답변", "북마크·복습"],
        "problem": "어느 장면에서 무엇을 이해하지 못했는지가 남아야 질문과 답변을 복습에 사용할 수 있습니다.",
        "role": "자체 강의 영상·시점별 자료와 모델을 연결하고 질문·복습 이력을 저장하는 후속 구현입니다.",
        "decision": "영상·질문 목록·답변 근거를 한 화면에 연결하고 세션별 접근과 중복 요청을 구분했습니다.",
        "result": "기존 API·DB 통합 검사 11개, 실제 모델 답변·근거·복습 저장, 오류 재시도·모바일 확인 기록.",
        "scope": "제공된 시점별 자료를 검색·참조합니다. 영상 자체 인식과 자동 전사는 구현 범위에 포함되지 않습니다.",
        "path": "projects/honbot/README.md",
    },
    {
        "title": "CourtCast", "subtitle": "시설 정보와 날씨·현장 제보를 비교하는 탐색",
        "type": "기존 서비스 구상 + 후속 API·저장 확장", "stack": "웹 UI · FastAPI · SQLite · 서울 공공데이터 · Open-Meteo",
        "image": "courtcast.png", "flow": ["시설 검색", "공식 예약정보", "날씨·제보", "즐겨찾기"],
        "problem": "테니스장 시설·공식 예약상품·날씨·현장 상태가 여러 곳에 흩어져 있어 비교가 어렵습니다.",
        "role": "기존 화면·서비스 구상을 공공 API, 캐시, 제보·즐겨찾기 저장 흐름으로 확장했습니다.",
        "decision": "외부 공식 정보와 사용자 제보의 출처를 나눠 보여 줍니다. 조회와 작성, 관심 시설의 재방문을 연결했습니다.",
        "result": "기존 API 검사 7개와 검색·제보·즐겨찾기·날씨 캐시, 브라우저 저장·재시작 기록.",
        "scope": "공식 예약처를 확인하는 탐색 서비스이며 이 앱 안에서 예약·결제하는 기능은 아닙니다.",
        "path": "WebService/Court/README.md",
    },
    {
        "title": "RC 데이터 스튜디오", "subtitle": "주행 데이터를 확인한 뒤 학습하는 웹 도구",
        "type": "RC 제작·학습 경험 + 후속 데이터 도구", "stack": "웹 UI · FastAPI · SQLite · TensorFlow",
        "image": "rc.png", "flow": ["이미지·명령값", "ZIP·세션 확인", "CNN 학습", "모델·추론"],
        "problem": "카메라 이미지와 조향·스로틀의 연결을 확인하지 않고 학습하면 입력 오류와 세션 문제를 놓칩니다.",
        "role": "3D 프린팅 차체·조이스틱 주행·CNN 경험을 바탕으로 조회·저장·학습·추론 도구를 확장했습니다.",
        "decision": "학습 전에 데이터 검토를 배치했습니다. 입력 세션과 이미지 해시를 확인해 중복·손상·출처를 구분합니다.",
        "result": "기존 데이터·API 검사 10개. 별도 합성 입력으로 1 epoch 학습·모델 저장·추론을 확인한 기록.",
        "scope": "원본 3쌍 조회와 합성 학습은 별도 범위입니다. 실물 차량 연결·주행 성능 검증 결과는 아닙니다.",
        "path": "projects/line-tracing-car/README.md",
    },
]

CATALOG = [
    ("웹·서비스", [
        ("HowToDo", "서비스·후속 확장"), ("SKALA Shop API", "학습 서비스·후속 확장"),
        ("Weather Flow", "프런트엔드 학습"), ("HONBOT", "학습 웹앱·후속 확장"),
        ("GOLABA", "업무 서비스 데모"), ("RC 데이터 스튜디오", "데이터 도구·후속 확장"),
        ("CourtCast", "탐색 서비스·후속 확장"), ("Local Design Studio", "로컬 편집기·MCP"),
    ]),
    ("AI·LLM", [
        ("Re:Work", "팀 프로젝트·비동기 서비스"), ("Re:Work MCP PoC", "개념검증"),
        ("RoomFit Agent", "배치 MVP·실행 미검증"), ("Rootkit", "온보딩·한국어 RAG 담당"),
        ("로봇 센서 RAG", "검색 개선 실험"), ("Developer Prompt ER", "교육용 AI 도구"),
        ("Text-to-SQL sLLM", "모델·LoRA 비교 실습"), ("AI Agent 종합실습", "LangGraph 초안"),
        ("Order Balance", "학습·후속 웹 확장"), ("DocLens", "로컬 RAG·후속 확장"),
        ("ToonVoice", "접근성 경험·후속 확장"),
    ]),
    ("데이터·인프라·학습", [
        ("Excel 상세행 병합·검증", "업무 데이터 도구"), ("금융·소비 예측", "시간누수 개선 실험"),
        ("3-tier Docker Compose", "웹·인프라 실습"), ("E-Commerce PostgreSQL", "SQL·성능 분석 실습"),
        ("모델 저장·API·MLOps", "서빙·관측 실습"), ("ML·DL 모델 비교", "교육 노트북"),
        ("GOLABA MSA 설계·회고", "팀 설계·개인 회고·학습"), ("Kubernetes·Kustomize·Helm", "배포 교육·샘플"),
    ]),
]


def paragraph(c: canvas.Canvas, text: str, x: float, top: float, width: float,
              size: float = 10, color: colors.Color = INK, bold: bool = False,
              leading: float | None = None, align: int = TA_LEFT,
              max_height: float | None = None) -> float:
    """목적: 위쪽 좌표를 기준으로 한글 문단을 그립니다.

    Args: c는 PDF 캔버스, text는 본문, x·top·width는 배치, 나머지는 서식과 높이 제한입니다.
    Returns: 실제 문단 높이입니다.
    Raises: ValueError: 문단이 지정된 높이나 페이지 경계를 넘는 경우입니다.
    Side Effects: 현재 PDF 페이지에 글자를 기록합니다.
    """
    style = ParagraphStyle("body", fontName="NanumBold" if bold else "Nanum",
                           fontSize=size, leading=leading or size * 1.5,
                           textColor=color, alignment=align, wordWrap="CJK")
    item = Paragraph(escape(text).replace("\n", "<br/>"), style)
    _, height = item.wrap(width, HEIGHT)
    if (max_height is not None and height > max_height) or top + height > HEIGHT - 24:
        raise ValueError(f"문단 배치 범위 초과: {text[:50]}")
    item.drawOn(c, x, HEIGHT - top - height)
    return height


def box(c: canvas.Canvas, x: float, top: float, width: float, height: float,
        fill: colors.Color = WHITE, radius: float = 10, stroke: bool = False) -> None:
    """목적: 둥근 모서리 배경을 페이지 위쪽 좌표로 그립니다.

    Args: c는 캔버스, x·top·width·height는 크기와 위치, fill·radius·stroke는 서식입니다.
    Returns: 없음.
    Raises: 없음.
    Side Effects: 현재 PDF 페이지에 도형을 기록합니다.
    """
    c.setFillColor(fill)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.roundRect(x, HEIGHT - top - height, width, height, radius, fill=1, stroke=int(stroke))


def linked_text(c: canvas.Canvas, text: str, url: str, x: float, top: float,
                width: float, size: float = 8, color: colors.Color = BLUE) -> None:
    """목적: 외부 근거로 이동할 수 있는 텍스트 링크를 그립니다.

    Args: c는 캔버스, text·url은 표시와 목적지, 나머지는 배치와 글자 서식입니다.
    Returns: 없음.
    Raises: ValueError: 문단이 페이지 경계를 넘는 경우입니다.
    Side Effects: PDF 페이지에 글자와 링크 주석을 기록합니다.
    """
    height = paragraph(c, text, x, top, width, size=size, color=color)
    c.linkURL(url, (x, HEIGHT - top - height, x + width, HEIGHT - top), relative=0)


def page_base(c: canvas.Canvas, number: int, section: str, dark: bool = False) -> None:
    """목적: 모든 페이지의 공통 바탕·상단 구분·하단 번호를 그립니다.

    Args: c는 캔버스, number는 쪽수, section은 구분, dark는 어두운 바탕 여부입니다.
    Returns: 없음.
    Raises: ValueError: 텍스트 배치가 페이지를 넘는 경우입니다.
    Side Effects: PDF 페이지의 배경과 공통 표기를 기록합니다.
    """
    c.setFillColor(NAVY if dark else IVORY)
    c.rect(0, 0, WIDTH, HEIGHT, fill=1, stroke=0)
    foreground = WHITE if dark else NAVY
    paragraph(c, "JANG HYEONJIN", MARGIN, 26, 240, 8, foreground, True)
    paragraph(c, section, WIDTH - MARGIN - 250, 26, 250, 8, foreground, align=2)
    c.setStrokeColor(colors.HexColor("#425166") if dark else LINE)
    c.line(MARGIN, 52, WIDTH - MARGIN, 52)
    paragraph(c, "PORTFOLIO  /  2026.12", MARGIN, 805, 260, 7, foreground)
    paragraph(c, f"{number:02d} / 17", WIDTH - MARGIN - 90, 805, 90, 7, foreground, align=2)


def draw_image(c: canvas.Canvas, name: str, x: float, top: float,
               width: float, height: float, inset: float = 0) -> None:
    """목적: 원본 비율을 유지해 실제 사진·스크린샷을 지정 영역 안에 배치합니다.

    Args: c는 캔버스, name은 assets/latest의 파일명, 나머지는 배치와 내부 여백입니다.
    Returns: 없음.
    Raises: OSError: 이미지가 없거나 읽을 수 없는 경우입니다.
    Side Effects: PDF 페이지에 이미지 데이터를 포함합니다. 입력 파일은 변경하지 않습니다.
    """
    image = ImageReader(str(ASSETS / name))
    iw, ih = image.getSize()
    scale = min((width - 2 * inset) / iw, (height - 2 * inset) / ih)
    dw, dh = iw * scale, ih * scale
    c.drawImage(image, x + (width - dw) / 2, HEIGHT - top - (height + dh) / 2,
                width=dw, height=dh, mask="auto")


def draw_flow(c: canvas.Canvas, steps: list[str], top: float) -> None:
    """목적: 사용자가 진행하는 네 단계를 같은 너비의 카드로 표시합니다.

    Args: c는 캔버스, steps는 단계 목록, top은 영역 위쪽 좌표입니다.
    Returns: 없음.
    Raises: ValueError: 단계 텍스트가 카드 높이를 넘는 경우입니다.
    Side Effects: PDF 페이지에 흐름 카드와 연결 표시를 기록합니다.
    """
    gap = 12
    width = (CONTENT - gap * (len(steps) - 1)) / len(steps)
    for index, step in enumerate(steps):
        x = MARGIN + index * (width + gap)
        box(c, x, top, width, 38, PALE, 6)
        paragraph(c, f"{index + 1:02d}", x + 9, top + 7, 22, 7, BLUE, True)
        paragraph(c, step, x + 28, top + 10, width - 35, 8.2, NAVY, True,
                  leading=11, max_height=24)
        if index < len(steps) - 1:
            paragraph(c, ">", x + width + 2, top + 10, gap - 2, 9, MUTED)


def draw_diagram(c: canvas.Canvas, kind: str, top: float, height: float) -> None:
    """목적: 화면 이미지가 없는 프로젝트의 확인된 구현 흐름을 도식화합니다.

    Args: c는 캔버스, kind는 rework 또는 rootkit, top·height는 배치 영역입니다.
    Returns: 없음.
    Raises: ValueError: 설명 문단이 지정 영역을 넘는 경우입니다.
    Side Effects: PDF 페이지에 설명용 도식을 기록하며 실제 화면으로 표시하지 않습니다.
    """
    box(c, MARGIN, top, CONTENT, height, NAVY, 12)
    paragraph(c, "IMPLEMENTATION FLOW", MARGIN + 24, top + 22, CONTENT - 48, 9, CORAL, True)
    if kind == "rework":
        rows = [("01  INPUT", "원천 CSV + 완성 PDF", "입력 자료와 결과물을 함께 읽기"),
                ("02  ORCHESTRATION", "API · Queue · Worker", "outbox · 실행 임대 · 체크포인트"),
                ("03  TOOLS + HUMAN", "업무 MCP · 검색 MCP · 담당자 확인", "계산 가능한 규칙과 사람의 판단 분리"),
                ("04  OUTPUT", "계산 규칙 · 근거 · 업무 매뉴얼", "미해결 판단을 남기고 다음 기간 초안으로")]
    else:
        rows = [("SERVICE", "업무·이메일 온보딩", "학습 키트 · 연습 · 피드백 · 기록"),
                ("MY PART", "한국어 연습 기능의 RAG 연동", "전체 서비스 안의 개인 담당 영역"),
                ("RAG FLOW", "연습 맥락 → 자료 검색 → 근거 연결", "학습 경험과 참고 자료를 연결"),
                ("LEARNING", "피드백 확인 · 다시 연습", "참고 근거를 읽고 표현을 수정하는 학습 흐름")]
    for index, (label, title, detail) in enumerate(rows):
        y = top + 61 + index * 63
        paragraph(c, label, MARGIN + 24, y, 125, 7, CORAL, True)
        paragraph(c, title, MARGIN + 157, y - 3, CONTENT - 181, 12, WHITE, True, max_height=32)
        paragraph(c, detail, MARGIN + 157, y + 19, CONTENT - 181, 8, colors.HexColor("#BDCBDD"), max_height=25)
        if index < 3:
            c.setStrokeColor(colors.HexColor("#425166"))
            c.line(MARGIN + 24, HEIGHT - y - 45, WIDTH - MARGIN - 24, HEIGHT - y - 45)


def project_page(c: canvas.Canvas, project: dict[str, Any], index: int) -> None:
    """목적: 실제 화면·사용 흐름·역할·결과를 한 장의 프로젝트 사례로 편집합니다.

    Args: c는 캔버스, project는 사례 데이터, index는 1부터 시작하는 사례 번호입니다.
    Returns: 없음.
    Raises: OSError: 이미지 접근 실패. ValueError: 문단 배치 범위 초과.
    Side Effects: PDF에 프로젝트 한 페이지를 추가합니다.
    """
    page_base(c, index + 2, f"SELECTED WORK  /  {index:02d}")
    paragraph(c, project["title"], MARGIN, 69, CONTENT, 27, NAVY, True, max_height=41)
    paragraph(c, project["subtitle"], MARGIN, 110, CONTENT, 12, INK, max_height=20)
    paragraph(c, project["type"], MARGIN, 138, CONTENT, 8, BLUE, True)
    paragraph(c, project["stack"], MARGIN, 154, CONTENT, 7.5, MUTED)
    if "image" in project:
        box(c, MARGIN, 178, CONTENT, 333, WHITE, 9, True)
        draw_image(c, project["image"], MARGIN, 178, CONTENT, 333, 7)
        caption = "실제 실행 화면 · 로컬 포트폴리오 기록"
    else:
        draw_diagram(c, project["diagram"], 178, 333)
        caption = "구현·역할 기록을 요약한 흐름도 · 실제 UI 캡처 아님"
    paragraph(c, caption, MARGIN, 516, CONTENT, 6.8, MUTED)
    draw_flow(c, project["flow"], 539)
    paragraph(c, project["problem"], MARGIN, 589, CONTENT, 9, INK, max_height=30)
    gutter = 23
    col = (CONTENT - gutter) / 2
    paragraph(c, "역할·경험", MARGIN, 631, col, 8.5, BLUE, True)
    paragraph(c, project["role"], MARGIN, 648, col, 9, INK, leading=14, max_height=56)
    paragraph(c, "구현에서 내린 판단", MARGIN + col + gutter, 631, col, 8.5, BLUE, True)
    paragraph(c, project["decision"], MARGIN + col + gutter, 648, col, 9, INK, leading=14, max_height=56)
    box(c, MARGIN, 716, CONTENT, 77, WHITE, 8)
    paragraph(c, "결과와 범위", MARGIN + 13, 726, 88, 8, CORAL, True)
    paragraph(c, project["result"], MARGIN + 103, 724, CONTENT - 116, 8, INK, leading=12, max_height=28)
    paragraph(c, project["scope"], MARGIN + 103, 753, CONTENT - 116, 7.3, MUTED, leading=11, max_height=28)
    url = project.get("url") or f"{REPO}/blob/main/{quote(project['path'])}"
    linked_text(c, "코드·상세 근거 보기", url, MARGIN + 13, 765, 82, 6.8)
    c.showPage()


def cover_page(c: canvas.Canvas) -> None:
    """목적: 실제 이력서 사진과 화면 미리보기로 포트폴리오 표지를 구성합니다.

    Args: c는 PDF 캔버스입니다.
    Returns: 없음.
    Raises: OSError: 입력 이미지 접근 실패. ValueError: 문단 배치 범위 초과.
    Side Effects: PDF에 표지 한 페이지를 추가합니다.
    """
    page_base(c, 1, "FRONTEND · PRODUCT · AI")
    paragraph(c, "흐름을 만들고,\n근거로 완성합니다.", MARGIN, 106, 335, 30, NAVY, True, leading=43)
    box(c, 393, 105, 166, 212, WHITE, 12)
    draw_image(c, "portrait.jpg", 399, 111, 154, 200)
    paragraph(c, "장현진", MARGIN, 245, 280, 32, NAVY, True)
    paragraph(c, "Jang Hyeonjin", MARGIN, 295, 280, 13, MUTED)
    paragraph(c, "사용자 화면에서 시작해\nAPI·데이터·AI의 근거까지 연결하는 개발자", MARGIN, 358, CONTENT, 19, NAVY, True, leading=29)
    paragraph(c, "입력·검토·확정의 흐름, 실제 저장되는 결과,\n그리고 다음 담당자가 다시 확인할 수 있는 기록을 함께 설계합니다.", MARGIN, 431, CONTENT, 11, MUTED, leading=18)
    c.setStrokeColor(LINE)
    c.line(MARGIN, HEIGHT - 498, WIDTH - MARGIN, HEIGHT - 498)
    for i, (big, small) in enumerate([("12", "대표 프로젝트"), ("27", "경험 자료 묶음"), ("04", "프로젝트 연계 수상")]):
        x = MARGIN + i * 179
        paragraph(c, big, x, 517, 100, 33, BLUE if i < 2 else CORAL, True)
        paragraph(c, small, x, 568, 150, 9, MUTED)
    thumb_width = (CONTENT - 20) / 3
    for i, (name, title) in enumerate([("pl.png", "셀장고"), ("howtodo.png", "HowToDo"), ("doclens.png", "DocLens")]):
        x = MARGIN + i * (thumb_width + 10)
        box(c, x, 618, thumb_width, 120, WHITE, 7, True)
        draw_image(c, name, x + 4, 622, thumb_width - 8, 112)
        paragraph(c, title, x, 748, thumb_width, 8, NAVY, True)
    linked_text(c, "github.com/KR-Nom", "https://github.com/KR-Nom", MARGIN, 780, 235, 8)
    paragraph(c, "2026.12 업데이트", WIDTH - MARGIN - 240, 780, 240, 8, MUTED, align=2)
    c.showPage()


def career_page(c: canvas.Canvas) -> None:
    """목적: 현장·연구·리더십 경험과 학력·교육을 읽기 쉬운 이력으로 구성합니다.

    Args: c는 PDF 캔버스입니다.
    Returns: 없음.
    Raises: ValueError: 문단 배치 범위 초과.
    Side Effects: PDF에 경력·교육 한 페이지를 추가합니다.
    """
    page_base(c, 2, "BACKGROUND")
    paragraph(c, "현장의 기준을\n서비스의 구조로", MARGIN, 79, CONTENT, 28, NAVY, True, leading=38)
    paragraph(c, "문서의 근거, 데이터의 일관성, 팀이 이어서 일할 수 있는 방식", MARGIN, 171, CONTENT, 10, MUTED)
    rows = [
        ("2026.02-05", "대신기공 · 폴란드 Płock 플랜트 QC 인턴", "현대엔지니어링 EPC 현장. Hydro Test 품질 문서·검사 데이터, PICS·WIR·MTC·ISO 도면 대조, Google Sheets 집계·조회 자동화."),
        ("2022.03-2025.06", "전남대학교 R.O.B LAB · 학부연구생", "전력·태양광·풍력·통신 시계열과 RNN·LSTM, 전처리·정규화 비교. 실험실장 6개월간 세미나·발표 양식·온라인 협업 운영."),
        ("2024", "LinkLike · 프로젝트 팀장", "기업과 지역 인재를 연결하는 SNS형 플랫폼. 서비스 방향 설정, 역할 분담, 진행 관리. 대학생 무한도전 프로젝트 장려상."),
        ("2023.10-11", "ICT이노베이션스퀘어 우수교육생 국외연수", "미국 뉴욕의 글로벌 ICT 기업·스타트업 연수. 현업·창업 세션과 로봇 관련 교육으로 기술을 서비스에 연결하는 관점 확장."),
    ]
    for i, (period, title, body) in enumerate(rows):
        top = 215 + i * 91
        paragraph(c, period, MARGIN, top + 1, 100, 8, BLUE, True)
        paragraph(c, title, MARGIN + 114, top, CONTENT - 114, 11, NAVY, True, max_height=34)
        paragraph(c, body, MARGIN + 114, top + 25, CONTENT - 114, 8.8, INK, leading=14, max_height=45)
        c.setStrokeColor(LINE)
        c.line(MARGIN, HEIGHT - top - 78, WIDTH - MARGIN, HEIGHT - top - 78)
    paragraph(c, "학력·교육", MARGIN, 598, CONTENT, 14, NAVY, True)
    edu = [
        "전남대학교 전기및반도체공학 학사 · 2018.03-2026.02",
        "SKALA 4기 · SK AX 생성형 AI 서비스 개발 과정 · 2026.07-현재",
        "Deep Dive Fullstack + GenAI · 2024.07-08",
        "패스트캠퍼스 Java&Spring 웹 개발 · 2024.03-05",
        "호남 ICT이노베이션스퀘어 AI융합 개발과정 · 2023.06-07",
    ]
    for i, text in enumerate(edu):
        paragraph(c, text, MARGIN, 632 + i * 27, CONTENT, 9.2, INK)
    c.showPage()


def awards_page(c: canvas.Canvas) -> None:
    """목적: 사용자 확인을 반영한 네 수상과 연결된 프로젝트 경험을 표시합니다.

    Args: c는 PDF 캔버스입니다.
    Returns: 없음.
    Raises: ValueError: 문단 배치 범위 초과.
    Side Effects: PDF에 수상 한 페이지를 추가합니다.
    """
    page_base(c, 15, "AWARDS")
    paragraph(c, "아이디어를 구현하고,\n결과를 설명한 경험", MARGIN, 78, CONTENT, 28, NAVY, True, leading=38)
    paragraph(c, "공공 문제 · 접근성 · 지역 인재 · 하드웨어 프로토타입", MARGIN, 174, CONTENT, 10, MUTED)
    awards = [
        ("2023.07", "대상", "전남권 사회문제해결 아이디어 공모전", "호남 ICT이노베이션스퀘어", "폐교·유휴공간 스마트팜 기획. 공공데이터·선형회귀·PyQt5 기반 분석·프로토타입·발표 담당. 전국대회 진출권."),
        ("2025.01", "최우수상", "전남대학교 자유학기 성과발표회", "전남대학교", "온도 감지 기반 충전 프로그램. Arduino 프로토타입, NFC Wireless Charging·UART, 온도·발열과 충전 동작 구현·검증."),
        ("2024.08", "우수상", "Deep Dive 프로젝트", "수도권 ICT이노베이션스퀘어", "시각장애인을 위한 웹툰 텍스트 추출·TTS 음성 안내. 후속 ToonVoice 확장과 수상 당시 프로젝트를 구분해 기록."),
        ("2024.09", "장려상", "대학생 무한도전 프로젝트", "전남인재평생교육진흥원", "LinkLike 기획·개발. 기업과 지역 인재를 연결하는 플랫폼의 팀장으로 서비스 방향·역할 분담·진행 관리."),
    ]
    for i, (date, rank, title, org, body) in enumerate(awards):
        top = 218 + i * 137
        box(c, MARGIN, top, CONTENT, 122, WHITE, 10)
        paragraph(c, date, MARGIN + 17, top + 15, 94, 8, MUTED)
        paragraph(c, rank, MARGIN + 17, top + 40, 100, 24, CORAL if i == 0 else BLUE, True)
        paragraph(c, title, MARGIN + 137, top + 14, CONTENT - 156, 11, NAVY, True, max_height=34)
        paragraph(c, org, MARGIN + 137, top + 42, CONTENT - 156, 7.5, MUTED)
        paragraph(c, body, MARGIN + 137, top + 61, CONTENT - 156, 8.5, INK, leading=13, max_height=52)
    c.showPage()


def catalog_page(c: canvas.Canvas) -> None:
    """목적: 27개 경험 자료를 성격별 세 열로 빠짐없이 요약합니다.

    Args: c는 PDF 캔버스입니다.
    Returns: 없음.
    Raises: ValueError: 항목 수 또는 문단 배치 범위가 맞지 않는 경우입니다.
    Side Effects: PDF에 전체 경험 목록 한 페이지를 추가합니다.
    """
    if sum(len(items) for _, items in CATALOG) != 27:
        raise ValueError("경험 목록은 27개여야 합니다.")
    page_base(c, 16, "EXPERIENCE CATALOG")
    paragraph(c, "27개의 경험 자료,\n하나의 작업 기준", MARGIN, 78, CONTENT, 27, NAVY, True, leading=37)
    paragraph(c, "제품·도구, PoC·MVP, 교육·실습을 구분합니다. 대표 12개와 겹치는 항목이\n포함되며 셀장고는 원본 27개 목록 밖의 최신 대표 프로젝트입니다.", MARGIN, 169, CONTENT, 9, MUTED, leading=15)
    gap = 14
    col = (CONTENT - 2 * gap) / 3
    number = 1
    for index, (category, items) in enumerate(CATALOG):
        x = MARGIN + index * (col + gap)
        paragraph(c, f"{len(items):02d}", x, 221, col, 31, BLUE if index < 2 else CORAL, True)
        paragraph(c, category, x, 271, col, 11, NAVY, True)
        for row, (title, tag) in enumerate(items):
            top = 312 + row * 40
            paragraph(c, f"{number:02d}", x, top + 1, 20, 7, BLUE, True)
            paragraph(c, title, x + 23, top, col - 23, 8.1, INK, True, leading=11, max_height=24)
            paragraph(c, tag, x + 23, top + 23, col - 23, 6.6, MUTED, leading=9, max_height=10)
            number += 1
    linked_text(c, "전체 경험 목록과 구현·검증 범위 보기", f"{REPO}/blob/main/portfolio/experience-catalog.md", MARGIN, 776, CONTENT, 8)
    c.showPage()


def closing_page(c: canvas.Canvas) -> None:
    """목적: 관심 분야와 협업 기준, 공개 연락처를 마무리 페이지로 표시합니다.

    Args: c는 PDF 캔버스입니다.
    Returns: 없음.
    Raises: ValueError: 문단 배치 범위 초과.
    Side Effects: PDF에 마지막 페이지를 추가합니다.
    """
    page_base(c, 17, "NEXT WORK", True)
    paragraph(c, "사용자가 다음 행동을\n선택할 수 있도록.", MARGIN, 112, CONTENT, 31, WHITE, True, leading=44)
    paragraph(c, "화면의 완료 표시와 실제 저장 결과가 같은지,\nAI의 문장과 조회·계산 근거가 연결되는지,\n실패와 미해결 상태가 다음 행동으로 이어지는지 확인합니다.", MARGIN, 242, CONTENT, 12, colors.HexColor("#C8D4E3"), leading=22)
    areas = [
        ("FRONTEND & PRODUCT", "입력·탐색·검토·확정의 사용자 흐름,\n반응형 화면과 API·저장의 연결"),
        ("DATA & AI", "RAG·Agent·MCP, 계산과 설명의 분리,\n출처·검증·예외가 보이는 서비스"),
        ("TEAM & DELIVERY", "기획과 역할 조율, 공통 계약,\n다음 담당자가 이어갈 수 있는 기록"),
    ]
    for i, (title, body) in enumerate(areas):
        top = 365 + i * 99
        paragraph(c, title, MARGIN, top, 200, 9, CORAL, True)
        paragraph(c, body, MARGIN + 210, top - 2, CONTENT - 210, 10, WHITE, leading=17)
        c.setStrokeColor(colors.HexColor("#425166"))
        c.line(MARGIN, HEIGHT - top - 65, WIDTH - MARGIN, HEIGHT - top - 65)
    paragraph(c, "장현진  /  Jang Hyeonjin", MARGIN, 691, CONTENT, 16, WHITE, True)
    linked_text(c, "jhn17577@gmail.com", "mailto:jhn17577@gmail.com", MARGIN, 729, CONTENT, 10, colors.HexColor("#B9CDF5"))
    linked_text(c, "github.com/KR-Nom", "https://github.com/KR-Nom", MARGIN, 752, CONTENT, 10, colors.HexColor("#B9CDF5"))
    paragraph(c, "검증 수치는 기존 기록입니다. 원 프로젝트·후속 확장·개인 역할의 상세 근거는 저장소 문서에 정리했습니다.", MARGIN, 783, CONTENT, 6.7, colors.HexColor("#A6B5C9"))
    c.showPage()


def build_pdf(font_regular: Path, font_bold: Path) -> Path:
    """목적: 폰트를 등록하고 17쪽 최신 포트폴리오 PDF를 생성합니다.

    Args: font_regular와 font_bold는 NanumGothic TrueType 폰트 파일 경로입니다.
    Returns: 생성한 PDF의 경로입니다.
    Raises: FileNotFoundError: 폰트·입력 이미지 누락. ValueError: 내용 배치 오류.
    Side Effects: 같은 디렉터리의 hyeonjin-portfolio.pdf만 생성하거나 덮어씁니다.
    """
    for path in (font_regular, font_bold):
        if not path.is_file():
            raise FileNotFoundError(f"폰트 파일을 찾을 수 없습니다: {path}")
    for name in ["portrait.jpg"] + [p["image"] for p in PROJECTS if "image" in p]:
        if not (ASSETS / name).is_file():
            raise FileNotFoundError(f"입력 이미지가 없습니다: {name}")
    pdfmetrics.registerFont(TTFont("Nanum", str(font_regular)))
    pdfmetrics.registerFont(TTFont("NanumBold", str(font_bold)))
    output = ROOT / "hyeonjin-portfolio.pdf"
    c = canvas.Canvas(str(output), pagesize=A4, pageCompression=1)
    c.setTitle("장현진 포트폴리오 | Frontend · Product · AI")
    c.setAuthor("장현진 / Jang Hyeonjin")
    c.setSubject("대표 프로젝트 12개, 경험 자료 27개, 경력·교육·수상")
    cover_page(c)
    career_page(c)
    for index, project in enumerate(PROJECTS, 1):
        project_page(c, project, index)
    awards_page(c)
    catalog_page(c)
    closing_page(c)
    c.save()
    return output


def main() -> None:
    """목적: 명령행에서 폰트 경로를 받아 PDF 생성 함수를 실행합니다.

    Args: 함수 인자 없음. 명령행의 --font-regular와 --font-bold를 읽습니다.
    Returns: 없음.
    Raises: SystemExit: 필수 인자 누락. 파일·배치 오류는 build_pdf에서 전달됩니다.
    Side Effects: PDF 한 파일을 생성·갱신하고 생성 위치를 콘솔에 출력합니다.
    """
    parser = argparse.ArgumentParser(description="최신 17쪽 포트폴리오 PDF를 생성합니다.")
    parser.add_argument("--font-regular", type=Path, required=True)
    parser.add_argument("--font-bold", type=Path, required=True)
    args = parser.parse_args()
    print(build_pdf(args.font_regular, args.font_bold))


if __name__ == "__main__":
    main()
