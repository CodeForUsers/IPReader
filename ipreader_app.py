import html

import streamlit as st

from utils import consultar_ip, extraer_ficha, limpiar_ip, validar_ip


def seguro(valor):
    return html.escape(str(valor), quote=True)

st.set_page_config(
    page_title="IP Reader",
    page_icon=":material/lan:",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap");

    :root {
        --fondo: #e7ecee;
        --superficie: #f4f7f8;
        --tinta: #1b2428;
        --tinta-suave: #3d4c53;
        --linea: #c5d0d4;
        --acento: #9a4a28;
        --acento-hover: #7d3b1f;
    }

    html, body, [data-testid="stAppViewContainer"], .stApp {
        background: var(--fondo);
        color: var(--tinta);
        font-family: "IBM Plex Sans", sans-serif;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stToolbar"] {
        display: none;
    }

    .block-container {
        padding-top: 2.4rem;
        padding-bottom: 3rem;
        max-width: 46rem;
    }

    h1, h2, h3, p, label, .stMarkdown, .stCaption {
        font-family: "IBM Plex Sans", sans-serif;
        color: var(--tinta);
    }

    h1 {
        font-size: 1.7rem;
        font-weight: 600;
        letter-spacing: -0.02em;
        margin-bottom: 0.2rem;
    }

    .lead {
        color: var(--tinta-suave);
        margin: 0 0 1.4rem 0;
        max-width: 38rem;
        line-height: 1.45;
    }

    [data-testid="stTextInput"] input {
        font-family: "IBM Plex Mono", monospace;
        background: var(--superficie);
        color: var(--tinta);
        border: 1px solid var(--linea);
        border-radius: 4px;
        caret-color: var(--acento);
    }

    [data-testid="stTextInput"] input::placeholder {
        color: #5c6d74;
        opacity: 1;
    }

    [data-testid="stTextInput"] input:focus {
        border-color: var(--acento);
        box-shadow: 0 0 0 1px var(--acento);
    }

    [data-testid="stForm"] {
        background: var(--superficie);
        border: 1px solid var(--linea);
        border-radius: 6px;
        padding: 0.85rem 0.9rem 0.7rem 0.9rem;
    }

    .stButton > button, [data-testid="stFormSubmitButton"] button {
        background: var(--acento);
        color: #f7f1ee;
        border: 0;
        border-radius: 4px;
        font-family: "IBM Plex Sans", sans-serif;
        font-weight: 500;
        min-height: 2.5rem;
        min-width: 7.5rem;
    }

    .stButton > button p, [data-testid="stFormSubmitButton"] button p,
    .stButton > button span, [data-testid="stFormSubmitButton"] button span {
        color: #f7f1ee !important;
    }

    .stButton > button:hover, [data-testid="stFormSubmitButton"] button:hover {
        background: var(--acento-hover);
        color: #f7f1ee;
    }

    .stButton > button:focus, [data-testid="stFormSubmitButton"] button:focus {
        outline: 2px solid var(--tinta);
        outline-offset: 2px;
    }

    .ip-leida {
        font-family: "IBM Plex Mono", monospace;
        font-size: 1.35rem;
        font-weight: 500;
        letter-spacing: -0.02em;
        margin: 1.6rem 0 0.2rem 0;
        word-break: break-all;
    }

    .aviso {
        color: var(--tinta-suave);
        margin: 0.3rem 0 1.1rem 0;
    }

    .fichas {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 0.8rem;
        align-items: stretch;
    }

    .bloque {
        background: var(--superficie);
        border: 1px solid var(--linea);
        border-radius: 6px;
        padding: 0.9rem 1rem 0.4rem 1rem;
        margin-bottom: 0;
        box-sizing: border-box;
    }

    .bloque h2 {
        font-size: 0.95rem;
        font-weight: 600;
        margin: 0 0 0.7rem 0;
    }

    .fila {
        display: grid;
        grid-template-columns: 8.2rem 1fr;
        gap: 0.6rem;
        padding: 0.38rem 0;
        border-top: 1px solid var(--linea);
        font-size: 0.95rem;
    }

    .fila:first-of-type {
        border-top: 0;
    }

    .fila span:first-child {
        color: var(--tinta-suave);
    }

    .fila span:last-child {
        font-family: "IBM Plex Mono", monospace;
        font-size: 0.9rem;
        word-break: break-word;
    }

    .pie {
        margin-top: 2.2rem;
        color: var(--tinta-suave);
        font-size: 0.85rem;
    }

    .pie a {
        color: var(--acento);
        text-underline-offset: 0.18em;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-top: 1.4rem;
        }

        .fila {
            grid-template-columns: 6.6rem 1fr;
        }

        .fichas {
            grid-template-columns: 1fr;
        }
    }

    ::selection {
        background: #d7c2b6;
        color: var(--tinta);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1>IP Reader</h1>", unsafe_allow_html=True)
st.markdown(
    '<p class="lead">Introduce una IPv4 o IPv6. La consulta sale de ip.guide y muestra red, operador y ubicación cuando existen.</p>',
    unsafe_allow_html=True,
)

with st.form("consulta"):
    dir_ip = st.text_input(
        "Dirección IP",
        placeholder="8.8.8.8 o 2001:4860:4860::8888",
    )
    enviado = st.form_submit_button("Consultar")

if enviado:
    ip = limpiar_ip(dir_ip)
    if not ip:
        st.error("Escribe una dirección IP para consultar.")
    elif not validar_ip(ip):
        st.error("Esa IP no es válida. Usa una IPv4 o IPv6, sin espacios de más.")
    else:
        with st.spinner("Consultando ip.guide…"):
            datos, error = consultar_ip(ip)

        if error:
            st.error(error)
        else:
            ficha = extraer_ficha(datos, ip)
            st.markdown(
                f'<p class="ip-leida">{seguro(ficha["ip"])}</p>',
                unsafe_allow_html=True,
            )
            if ficha["sin_datos_publicos"]:
                st.markdown(
                    '<p class="aviso">Esta dirección no tiene ASN ni ubicación públicos. El CIDR sí puede aparecer.</p>',
                    unsafe_allow_html=True,
                )

            st.markdown(
                f"""
                <div class="fichas">
                    <div class="bloque">
                        <h2>Red</h2>
                        <div class="fila"><span>CIDR</span><span>{seguro(ficha["cidr"])}</span></div>
                        <div class="fila"><span>ASN</span><span>{seguro(ficha["asn"])}</span></div>
                        <div class="fila"><span>Proveedor</span><span>{seguro(ficha["proveedor"])}</span></div>
                        <div class="fila"><span>Organización</span><span>{seguro(ficha["organizacion"])}</span></div>
                    </div>
                    <div class="bloque">
                        <h2>Ubicación</h2>
                        <div class="fila"><span>País</span><span>{seguro(ficha["pais"])}</span></div>
                        <div class="fila"><span>Ciudad</span><span>{seguro(ficha["ciudad"])}</span></div>
                        <div class="fila"><span>Zona horaria</span><span>{seguro(ficha["zona"])}</span></div>
                        <div class="fila"><span>Latitud</span><span>{seguro(ficha["latitud"])}</span></div>
                        <div class="fila"><span>Longitud</span><span>{seguro(ficha["longitud"])}</span></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if ficha["coords"] is not None:
                lat, lon = ficha["coords"]
                st.map({"lat": [lat], "lon": [lon]}, zoom=4, height=320)

st.markdown(
    '<p class="pie">Datos de <a href="https://ip.guide/">ip.guide</a>. La ubicación es aproximada.</p>',
    unsafe_allow_html=True,
)
