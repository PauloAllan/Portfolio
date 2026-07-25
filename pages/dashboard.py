import streamlit as st

# 1. Configuração da página (Deve ser o primeiro comando Streamlit)
st.set_page_config(
    page_title="Dashboard Executivo: Monitoramento de KPIs Logísticos",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Injeção de CSS Moderno e Integrado ao Power BI
st.markdown(
    """
    <style>
    @import url('https://googleapis.com');
    
    :root {
        --bg: #0B0E14; /* Escuro profundo para combinar com a moldura do Power BI */
        --surface: #151922;
        --surface-hover: #1E2533;
        --border: #262F41;
        --text: #F3F4F6;
        --accent: #3B82F6;
    }

    /* Reset global do Streamlit */
    [data-testid="stHeader"], 
    [data-testid="stSidebar"], 
    [data-testid="stSidebarCollapseButton"], 
    #MainMenu, footer, header {
        display: none !important;
        visibility: hidden !important;
    }

    .stApp {
        background-color: var(--bg);
        color: var(--text);
        font-family: 'Inter', sans-serif;
    }

    /* Redução de margens para focar no conteúdo */
    .block-container {
        max-width: 60% !important;
        padding: 1rem 3rem !important;
    }

    /* Alinhamento perfeito do título e botão */
    .header-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-bottom: 1.5rem;
        border-bottom: 1px solid var(--border);
        margin-bottom: 1.5rem;
    }

    .main-title {
        font-size: 24px;
        font-weight: 700;
        letter-spacing: -0.03em;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    /* Customização do botão "Voltar" */
    .stButton > button {
        background-color: var(--surface) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 8px !important;
        font-size: 14px !important;
        font-weight: 500 !important;
        padding: 0.5rem 1.2rem !important;
        transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }

    .stButton > button:hover {
        background-color: var(--surface-hover) !important;
        border-color: var(--accent) !important;
        box-shadow: 0 0 12px rgba(59, 130, 246, 0.2) !important;
    }

    /* Container do Iframe (Aspect Ratio 16:9 Nativo) */
    .powerbi-wrapper {
        position: relative;
        width: 100%;
        padding-top: 50.25%; /* Força a proporção 16:9 exata do Power BI */
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
        background: #000;
    }

    .powerbi-wrapper iframe {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 3. Estrutura do Cabeçalho com Flexbox via HTML (Mais preciso que st.columns)
st.markdown(
    """
    <div class="header-container">
        <h2 class="main-title">📊 Dashboard Executivo: Monitoramento de KPIs Logísticos </h2>
        <div id="btn-placeholder"></div>
    </div>
    """,
    unsafe_allow_html=True
)

# Inserção do botão no canto superior direito usando colunas apenas para o gatilho do Streamlit
col_space, col_btn = st.columns([5, 1])
with col_btn:
    if st.button("⬅️ Voltar ao Portfólio", use_container_width=True):
        st.switch_page("app.py")

# 4. Renderização do Power BI com Proporção Responsiva
POWER_BI_URL = "https://app.powerbi.com/view?r=eyJrIjoiNTYxMTE3NjItMGE1Yy00MTQ4LWJkMjItYjhmMGQxZDBjZjg1IiwidCI6IjQwYmEzNmQ5LTQ0YmEtNGE0Ni1iM2FjLTIxYjFlMGQ0YzE5YiJ9"

st.markdown(
    f"""
    <div class="powerbi-wrapper">
        <iframe src="{POWER_BI_URL}" allowFullScreen="true"></iframe>
    </div>
    """,
    unsafe_allow_html=True
)
