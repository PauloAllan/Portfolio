from pathlib import Path
from html import escape
import base64
import streamlit as st


def _uri(path: str) -> str:
    file_path = Path(path)
    if not file_path.exists():
        return ""
    mime = "image/svg+xml" if file_path.suffix == ".svg" else "image/png"
    return f"data:{mime};base64,{base64.b64encode(file_path.read_bytes()).decode()}"


def skill_grid(skills: list[dict]) -> None:
    cards = "".join(
        f'<article class="skill-card reveal"><img src="{escape(_uri(skill["icon"]) or skill["icon"])}" alt=""/><div><h3>{escape(skill["name"])}</h3><p>{escape(skill["description"])}</p></div></article>'
        for skill in skills
    )
    st.markdown(f'<div class="skills-grid">{cards}</div>', unsafe_allow_html=True)


def stat_grid(stats: list[tuple[str, str]]) -> None:
    cards = "".join(f'<article class="stat-card"><strong>{number}</strong><span>{escape(label)}</span></article>' for number, label in stats)
    st.markdown(f'<div class="stats-grid">{cards}</div>', unsafe_allow_html=True)


def project_grid(projects: list[dict]) -> None:
    markup = []
    for project in projects:
        image = _uri(project["image"])
        tags = "".join(f"<span>{escape(tag)}</span>" for tag in project["technologies"])
        markup.append(
            f'''<article class="project-card reveal">
                <div class="project-image"><img src="{image}" alt="Prévia de {escape(project['name'])}"/></div>
                <div class="project-content"><div class="project-title"><h3>{escape(project['name'])}</h3><span class="project-index">{escape(project['id'])}</span></div>
                <p>{escape(project['description'])}</p><div class="tags">{tags}</div>
                <div class="project-links"><a href="{escape(project['github'])}" target="_blank" rel="noreferrer">GitHub ↗</a><a href="{escape(project['demo'])}" target="_blank" rel="noreferrer">Demo ↗</a></div></div>
            </article>'''
        )
    st.markdown(f'<div class="projects-grid">{"".join(markup)}</div>', unsafe_allow_html=True)


def certificate_gallery(certificates: list[dict]) -> None:
    markup = []
    modals = []
    for index, certificate in enumerate(certificates):
        image = _uri(certificate["image"])
        modal_id = f"certificate-{index}"
        destination = certificate.get("url", f"#{modal_id}")
        markup.append(
            f'''<a class="certificate-card reveal" href="{escape(destination)}" {'target="_blank" rel="noreferrer"' if certificate.get('url') else ''} aria-label="Abrir certificado {escape(certificate['name'])}">
                <div class="certificate-image"><img src="{image}" alt="Certificado {escape(certificate['name'])}"/><span>Ver certificado ↗</span></div>
                <div><h3>{escape(certificate['name'])}</h3><p>{escape(certificate['institution'])} <b>·</b> {escape(certificate['year'])}</p></div>
            </a>'''
        )
        if not certificate.get("url"):
            modals.append(
                f'''<div id="{modal_id}" class="certificate-modal"><a class="modal-backdrop" href="#certificados" aria-label="Fechar"></a>
                    <div class="modal-content"><a class="modal-close" href="#certificados" aria-label="Fechar">×</a><img src="{image}" alt="Certificado {escape(certificate['name'])}"/></div></div>'''
            )
    st.markdown(f'<div class="certificates-grid">{"".join(markup)}</div>{"".join(modals)}', unsafe_allow_html=True)
