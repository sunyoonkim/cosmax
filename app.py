"""
MockupFactory · 화장품 패키지 목업 생성기
Streamlit Cloud 배포용 진입점

기존에 만들어둔 순수 HTML/CSS/JS 앱(mockup_factory.html)을
Streamlit 컴포넌트(iframe)로 그대로 임베드하는 방식입니다.
- 파일 업로드, 캔버스 합성, Before/After 슬라이더, 샘플 검색 등
  모든 JS 로직이 원본 그대로 동작합니다.
- 외부 리소스(폰트/CDN)에 의존하지 않는 완전 자체완결형 HTML이라
  Streamlit Cloud처럼 네트워크가 제한된 환경에서도 문제없이 렌더링됩니다.
"""

import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

# ------------------------------------------------------------------
# 페이지 기본 설정
# ------------------------------------------------------------------
st.set_page_config(
    page_title="MockupFactory · 화장품 패키지 목업 생성기",
    page_icon="🧴",
    layout="wide",
)

# Streamlit 기본 여백/헤더를 최소화해서 내장 HTML이 꽉 차 보이도록 조정
st.markdown(
    """
    <style>
        .block-container {padding-top: 0rem; padding-bottom: 0rem; padding-left: 0rem; padding-right: 0rem;}
        header[data-testid="stHeader"] {height: 0rem;}
        iframe {border: none;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# 원본 HTML 로드 & 렌더링
# ------------------------------------------------------------------
HTML_FILE = Path(__file__).parent / "mockup_factory.html"

if not HTML_FILE.exists():
    st.error(
        f"'{HTML_FILE.name}' 파일을 찾을 수 없습니다. "
        "app.py와 같은 폴더에 mockup_factory.html이 있는지 확인해주세요."
    )
else:
    html_content = HTML_FILE.read_text(encoding="utf-8")
    # 내부 콘텐츠 길이가 길어서(샘플 리스트 등) 넉넉하게 높이를 잡고,
    # scrolling=True로 내부 스크롤도 자연스럽게 허용합니다.
    components.html(html_content, height=2400, scrolling=True)
