import streamlit as st

from components.cards import certificate_gallery, project_grid, skill_grid, stat_grid
from components.footer import footer
from components.hero import hero
from components.navbar import navbar
from components.section import section_heading
from components.timeline import about_timeline
from components.utils import load_json, load_styles


st.set_page_config(
    page_title="Paulo Allan | Python & BI",
    page_icon="assets/foto.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_styles()

skills = load_json("data/skills.json")
projects = load_json("data/projects.json")
certificates = load_json("data/certificates.json")

navbar()
hero()

st.markdown('<section id="tecnologias" >', unsafe_allow_html=True)
section_heading("Tecnologias que movem minhas soluções", "Ferramentas que uso para transformar dados e processos em resultados.")
skill_grid(skills)
st.markdown("</section>", unsafe_allow_html=True)

st.markdown('<section id="sobre" class="content-section about-section">', unsafe_allow_html=True)
section_heading("Sobre mim", "Tecnologia com foco em impacto, clareza e evolução contínua.")
about_timeline()
st.markdown("</section>", unsafe_allow_html=True)

st.markdown('<section class="content-section stats-section">', unsafe_allow_html=True)
stat_grid([
    ("50%", "Redução em processo diário"),
    ("+10h", "Liberadas por semana"),
    ("2", "Projetos de dados no portfólio"),
    ("6", "Certificações relevantes"),
])
st.markdown("</section>", unsafe_allow_html=True)

st.markdown('<section id="projetos" class="content-section">', unsafe_allow_html=True)
section_heading("Projetos em destaque", "Aplicações pensadas para simplificar rotinas e gerar decisões melhores.")
project_grid(projects)
st.markdown("</section>", unsafe_allow_html=True)

st.markdown('<section id="certificados" class="content-section">', unsafe_allow_html=True)
section_heading("Certificados", "Uma trilha de aprendizado contínuo, da base técnica à aplicação prática.")
certificate_gallery(certificates)
st.markdown("</section>", unsafe_allow_html=True)

st.markdown('<section id="contato" class="content-section contact-section">', unsafe_allow_html=True)
section_heading("Vamos conversar?", "Estou disponível para oportunidades, projetos e boas trocas sobre tecnologia.")
st.markdown(
    """
    <div class="contact-card reveal">
      <div><span class="eyebrow">Contato</span><h3>Transformando ideias em soluções.</h3><p>Entre em contato por uma das redes abaixo ou envie um e-mail.</p></div>
      <div class="contact-links">
        <a href="https://github.com/PauloAllan" target="_blank" rel="noreferrer">GitHub <span>↗</span></a>
        <a href="https://www.linkedin.com/in/pauloallan" target="_blank" rel="noreferrer">LinkedIn <span>↗</span></a>
        <a href="mailto:pauloosilbat@gmail.com">E-mail <span>↗</span></a>
        <a href="https://wa.me/5521974195484" target="_blank" rel="noreferrer">WhatsApp <span>↗</span></a>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown("</section>", unsafe_allow_html=True)

footer()
