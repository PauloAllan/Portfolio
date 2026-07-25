from pathlib import Path
import base64
import json
import streamlit as st


def load_styles() -> None:
    st.markdown(f"<style>{Path('css/style.css').read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def load_json(path: str) -> list[dict]:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def file_data_uri(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        return ""
    mime = "application/pdf" if file_path.suffix == ".pdf" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(file_path.read_bytes()).decode()}"
