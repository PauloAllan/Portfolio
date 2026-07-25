import streamlit as st
from components.utils import load_json, load_styles
from components.navbar import navbar

load_styles()

navbar()

st.set_page_config(
    page_title="Dashboard Executivo | Paulo Allan",
    layout="wide",
    initial_sidebar_state="collapsed",
)

POWER_BI_URL = "https://app.powerbi.com/view?r=eyJrIjoiNTYxMTE3NjItMGE1Yy00MTQ4LWJkMjItYjhmMGQxZDBjZjg1IiwidCI6IjQwYmEzNmQ5LTQ0YmEtNGE0Ni1iM2FjLTIxYjFlMGQ0YzE5YiJ9"

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root{
    --bg:#0D1117;
    --surface:#161B22;
    --surface-hover:#1F2937;
    --border:#30363D;
    --text:#FFFFFF;
    --muted:#B6C2D4;
    --blue:#3B82F6;
}

#MainMenu,
header,
footer,
[data-testid="stHeader"],
[data-testid="stSidebar"],
[data-testid="stSidebarCollapseButton"]{
    display:none !important;
}

html{
    scroll-behavior:smooth;
}

.stApp{
    background:var(--bg);
    color:var(--text);
    font-family:'Inter',sans-serif;
}

.block-container{
    max-width:1400px;
    padding:2rem 3rem;
}

/* Cabeçalho */

.header{
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:30px;
}

.title h1{
    margin:0;
    font-size:2rem;
    font-weight:800;
    letter-spacing:-1px;
}

.title p{
    margin-top:8px;
    color:var(--muted);
    font-size:20px;
}

/* Botão */

.stButton>button{
    background:var(--surface);
    color:white;
    border:1px solid var(--border);
    border-radius:10px;
    padding:.65rem 1rem;
    font-weight:600;
    transition:.25s;
}

.stButton>button:hover{
    border-color:var(--blue);
    background:var(--surface-hover);
    transform:translateY(-2px);
}

/* Card */

.dashboard-card{

    background:var(--surface);

    border:1px solid var(--border);

    border-radius:16px;

    overflow:hidden;

    box-shadow:0 20px 50px rgba(0,0,0,.25);

}

.dashboard-header{

    padding:22px 28px;

    border-bottom:1px solid var(--border);

}

.dashboard-header h2{

    margin:0;

    font-size:30px;

}

.dashboard-header p{

    margin-top:8px;

     font-size:20px;

    color:var(--muted);

}

/* Iframe */

.powerbi{

    position:relative;

    width:100%;

    padding-top:56.25%;

}

.powerbi iframe{

    position:absolute;

    inset:0;

    width:100%;

    height:100%;

    border:none;

}

</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns([5,1])

with col1:
    st.markdown("""
    <div class="title">
        <h1>📊 Dashboard Executivo</h1>
        <p>Monitoramento de KPIs Logísticos utilizando Power BI.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.write("")
    st.write("")
    if st.button("⬅ Voltar", use_container_width=True):
        st.switch_page("app.py")

st.markdown(
    f"""
    <div class="dashboard-card">
        <div class="dashboard-header">
            <h2>Power BI Dashboard</h2>
            <p>Visualização interativa com indicadores operacionais, desempenho logístico e métricas estratégicas.</p>
        </div>
        <div class="powerbi">
            <iframe src="{POWER_BI_URL}" allowfullscreen="true"></iframe>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)