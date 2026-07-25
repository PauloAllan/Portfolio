import streamlit as st

# REGRA DE OURO DO STREAMLIT: set_page_config DEVE ser a primeira linha de código executada
st.set_page_config(
    page_title="Dashboard Executivo | Paulo Allan",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Agora sim você carrega os componentes e estilos externos
from components.utils import load_json, load_styles
from components.navbar import navbar

load_styles()
navbar()

POWER_BI_URL = "https://app.powerbi.com/view?r=eyJrIjoiNTYxMTE3NjItMGE1Yy00MTQ4LWJkMjItYjhmMGQxZDBjZjg1IiwidCI6IjQwYmEzNmQ5LTQ0YmEtNGE0Ni1iM2FjLTIxYjFlMGQ0YzE5YiJ9"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0D1117;
    --surface: #161B22;
    --surface-hover: #1F2937;
    --border: #30363D;
    --text: #FFFFFF;
    --muted: #B6C2D4;
    --blue: #3B82F6;
}

#MainMenu, header, footer, [data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="stSidebarCollapseButton"] {
    display: none !important;
}

html {
    scroll-behavior: smooth;
}

.stApp {
    background: var(--bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1400px;
    padding: 2rem 3rem;
}

/* Cabeçalho alinhado */
.title h1 {
    margin: 0;
    font-size: 2.2rem;
    font-weight: 800;
    letter-spacing: -1px;
}

.title p {
    margin-top: 6px;
    margin-bottom: 0;
    color: var(--muted);
    font-size: 18px;
}

/* Estilização do Botão Voltar para alinhar verticalmente no meio */
div[data-testid="stColumn"] {
    display: flex;
    align-items: center;
}

.stButton>button {
    background: var(--surface);
    color: white;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: .65rem 1rem;
    font-weight: 600;
    transition: .25s;
}

.stButton>button:hover {
    border-color: var(--blue);
    background: var(--surface-hover);
    transform: translateY(-2px);
}

/* Card */
.dashboard-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 20px 50px rgba(0,0,0,.25);
    margin-top: 20px;
}

.dashboard-header {
    padding: 24px 28px;
    border-bottom: 1px solid var(--border);
}

.dashboard-header h2 {
    margin: 0;
    font-size: 24px;
    font-weight: 700;
}

.dashboard-header p {
    margin-top: 6px;
    margin-bottom: 0;
    font-size: 16px;
    color: var(--muted);
}

/* Container do Iframe (Proporção Perfeita de Vídeo 16:9) */
.powerbi-container {
    position: relative;
    width: 100%;
    padding-top: 56.25%; /* Mantém a proporção HD */
    background: #000;
}

.powerbi-container iframe {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# Linha do Cabeçalho: Título à esquerda, Botão à direita
col1, col2 = st.columns([4, 1])

with col1:
    st.markdown("""
    <div class="title">
        <h1>📊 Dashboard Executivo</h1>
        <p>Monitoramento de KPIs Logísticos utilizando Power BI.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    # O CSS injetado garante que este botão fique alinhado horizontalmente ao título
    if st.button("⬅ Voltar", use_container_width=True):
        st.switch_page("app.py")

# Exibição do Card com o Dashboard Embutido
st.markdown(
    f"""
    <div class="dashboard-card">
        <div class="dashboard-header">
            <h2>Power BI Dashboard</h2>
            <p>Visualização interativa com indicadores operacionais, desempenho logístico e métricas estratégicas.</p>
        </div>
        <div class="powerbi-container">
            <iframe src="{POWER_BI_URL}" allowfullscreen="true"></iframe>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
