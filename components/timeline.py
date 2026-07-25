import streamlit as st


def about_timeline() -> None:
    st.markdown(
        """
        <div class="about-grid">
          <article class="about-copy reveal"><span class="eyebrow">Minha jornada</span><h3>Dados, automação e visão de negócio para operações mais eficientes.</h3><p>Sou Paulo Allan da Silva Batista, profissional de dados com experiência em logística de grande porte e gerenciamento de risco operacional. Na OpenTech, alocado na Lactalis Brasil, atuo na investigação de dados, conformidade do PGR e acompanhamento de indicadores.</p><p>Desenvolvo pipelines em Python e PostgreSQL, dashboards em Power BI e automações que reduzem atividades manuais. Combino análise técnica, comunicação com stakeholders e storytelling com dados para apoiar decisões corporativas.</p><a href="#contato" class="text-link">Vamos conversar <span>→</span></a></article>
          <div class="timeline reveal">
            <div class="timeline-item"><span>2023</span><div><i></i><h4>Humanitarian Calçados</h4><p>Auditoria e controle de estoque</p></div></div>
            <div class="timeline-item"><span>2024</span><div><i></i><h4>Técnico em Informática</h4><p>SENAC RJ</p></div></div>
            <div class="timeline-item"><span>2024</span><div><i></i><h4>OpenTech Sistemas</h4><p>Gerenciamento de risco operacional</p></div></div>
            <div class="timeline-item current"><span>Hoje</span><div><i></i><h4>BI, dados e automação</h4><p>Gestão de TI na Estácio de Sá · conclusão prevista em 2027</p></div></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
