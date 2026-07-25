from components.utils import file_data_uri
import streamlit as st


def hero() -> None:
    photo = file_data_uri("assets/foto.png")
    cv = file_data_uri("assets/curriculo.pdf")
    cv_button = (
        f'<a class="button button-ghost" href="{cv}" download="Curriculo_Paulo_Allan.pdf">Download CV <span>↓</span></a>'
        if cv else '<a class="button button-ghost" href="#contato">Download CV <span>↓</span></a>'
    )
    st.markdown(
        f"""
        <section id="inicio" class="hero-grid">
          <div class="hero-copy reveal">
            <div class="availability"><i></i> Disponível para novas oportunidades</div>
            <p class="hero-kicker">Olá, eu sou</p>
            <h1>Paulo<br/><em>Allan.</em></h1>
            <p class="hero-role">BI Analyst <span>·</span> Python <span>·</span> SQL <span>·</span> Dados </p>
            <p class="hero-description">Profissional de tecnologia com experiência em operações e gerenciamento de riscos, atuando na análise de dados, melhoria de processos e construção de soluções para apoiar decisões de negócio. Atualmente desenvolvendo projetos com Python, SQL, Power BI e Inteligência Artificial.</p>
            <div class="hero-actions">
              <a class="button button-primary" href="https://github.com/PauloAllan" target="_blank" rel="noreferrer">GitHub <span>↗</span></a>
              <a class="button button-secondary" href="https://www.linkedin.com/in/pauloallan" target="_blank" rel="noreferrer">LinkedIn <span>↗</span></a>
              {cv_button}
            </div>
          </div>
          <div class="hero-portrait reveal">
            <div class="portrait-orbit orbit-one"></div><div class="portrait-orbit orbit-two"></div>
            <div class="portrait-frame"><img src="{photo}" alt="Foto de Paulo Allan" /></div>
            <div class="portrait-tag tag-top">Python</div><div class="portrait-tag tag-bottom">Data & BI</div>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )
