import streamlit as st


def navbar() -> None:
    st.markdown(
        """
        <nav class="navbar">
          <a class="brand" href="#inicio" aria-label="Ir para o início">P <span>.</span> A</a>
          <div class="nav-links">
            <a href="#sobre">Sobre</a><a href="#projetos">Projetos</a>
            <a href="#certificados">Certificados</a><a href="#contato">Contato</a>
          </div>
          <a class="nav-cta" href="#contato">Vamos conversar <span>→</span></a>
        </nav>
        """,
        unsafe_allow_html=True,
    )
