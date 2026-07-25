import streamlit as st


def section_heading(title: str, description: str) -> None:
    st.markdown(
        f'<div class="section-heading reveal"><span class="eyebrow">Portfólio</span><h2>{title}</h2><p>{description}</p></div>',
        unsafe_allow_html=True,
    )
