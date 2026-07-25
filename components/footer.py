import streamlit as st


def footer() -> None:
    st.markdown(
        """<footer><span>© Paulo Allan</span><span>Desenvolvido com <b>Python</b> e <b>Streamlit</b>.</span><a href="#inicio">Voltar ao topo ↑</a></footer>""",
        unsafe_allow_html=True,
    )
