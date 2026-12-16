import streamlit as st

PALETA_ELEGIDA = "clinico_limpio"

PALETAS_PREDEFINIDAS = {
    "clinico_limpio": {
        "color_fondo_pagina": "#F7FAFC",
        "color_superficie_suave": "#DBE8F3",
        "color_azul_clinico": "#2E6B8A",
        "color_tinta": "#0C2340",
        "color_rosa_apagado": "#C46D85",
        "color_superficie_rosa": "#F4E3E8",
        "color_fondo_sidebar": "#FFFFFF",
        "color_fondo_tarjetas": "#FFFFFF",
        "color_borde_tarjetas": "#DBE8F3",
        "color_titulo_principal": "#0C2340",
        "color_encabezado_seccion": "#0C2340",
        "color_subtitulo": "#2E6B8A",
        "color_texto_general": "#0C2340",
        "color_acento_menu": "#2E6B8A",
        "color_texto_menu_activo": "#FFFFFF",
        "color_fondo_menu_hover": "#DBE8F3",
        "color_grafico_primario": "#2E6B8A",
        "color_grafico_secundario": "#7FAAC2",
        "color_grafico_alerta": "#C46D85",
    },
}

paleta_base = PALETAS_PREDEFINIDAS[PALETA_ELEGIDA]

CONFIGURACION_ESTILO = {
    "familia_fuente": '"Manrope", extralight, ui-sans-serif, system-ui, sans-serif',
    "familia_fuente_mono": '"IBM Plex Mono", ui-monospace, monospace',
    "tamano_titulo_principal": "52px",
    "tamano_encabezado_seccion": "46px",
    "tamano_subtitulo": "30px",
    "tamano_texto_general": "20px",
    "tamano_etiqueta_caption": "15px",
    "tamano_menu_lateral": "9px",
    "tamano_barra_horizontal": "9px",
    "ancho_menu_lateral": "100px",
    "tamano_codigo": "12px",
    "separacion_columnas": "32px",
    "radio_borde_tarjetas": "24px",
    "alineacion_titulo_principal": "left",
    "alineacion_encabezado_seccion": "center",
    "alineacion_subtitulo": "left",
    "color_fondo_pagina": paleta_base["color_fondo_pagina"],
    "color_superficie_suave": paleta_base["color_superficie_suave"],
    "color_azul_clinico": paleta_base["color_azul_clinico"],
    "color_tinta": paleta_base["color_tinta"],
    "color_rosa_apagado": paleta_base["color_rosa_apagado"],
    "color_superficie_rosa": paleta_base["color_superficie_rosa"],
    "color_fondo_sidebar": paleta_base["color_fondo_sidebar"],
    "color_fondo_tarjetas": paleta_base["color_fondo_tarjetas"],
    "color_borde_tarjetas": paleta_base["color_borde_tarjetas"],
    "color_titulo_principal": paleta_base["color_titulo_principal"],
    "color_encabezado_seccion": paleta_base["color_encabezado_seccion"],
    "color_subtitulo": paleta_base["color_subtitulo"],
    "color_texto_general": paleta_base["color_texto_general"],
    "color_acento_menu": paleta_base["color_acento_menu"],
    "color_texto_menu_activo": paleta_base["color_texto_menu_activo"],
    "color_fondo_menu_hover": paleta_base["color_fondo_menu_hover"],
    "color_grafico_primario": paleta_base["color_grafico_primario"],
    "color_grafico_secundario": paleta_base["color_grafico_secundario"],
    "color_grafico_alerta": paleta_base["color_grafico_alerta"],
    "plantilla_plotly": "plotly_white",
}


def aplicar_estilos_dashboard():
    """Inyecta el sistema de diseno Clinico limpio con tarjetas Bento y tipografia Manrope."""
    estilo = CONFIGURACION_ESTILO

    bloque_css = f"""<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {{
    --font-sans: {estilo["familia_fuente"]};
    --font-mono: {estilo["familia_fuente_mono"]};
}}

header[data-testid="stHeader"] {{
    background: transparent !important;
    height: 0px !important;
    min-height: 0px !important;
    padding: 0 !important;
    overflow: visible !important;
}}

[data-testid="stToolbarActions"],
[data-testid="stAppDeployButton"],
[data-testid="stMainMenu"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] {{
    display: none !important;
}}

[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"] {{
    display: flex !important;
    position: fixed !important;
    top: 12px !important;
    left: 12px !important;
    z-index: 999999 !important;
    background-color: {estilo["color_superficie_suave"]} !important;
    border-radius: 10px !important;
}}

html, body, .stApp, [data-testid="stAppViewContainer"] {{
    background-color: {estilo["color_fondo_pagina"]} !important;
    font-family: {estilo["familia_fuente"]} !important;
    color: {estilo["color_texto_general"]} !important;
}}

.block-container,
[data-testid="stMainBlockContainer"] {{
    padding-top: 0rem !important;
    padding-bottom: 2rem !important;
    padding-left: 5rem !important;
    padding-right: 5rem !important;
    max-width: 100% !important;
}}

[data-testid="stHorizontalBlock"] {{
    gap: {estilo["separacion_columnas"]} !important;
}}

@media (min-width: 641px) {{
    [data-testid="stHorizontalBlock"] {{
        flex-wrap: nowrap !important;
    }}

    [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {{
        min-width: 0 !important;
    }}
}}

/* Ocultar el circulo nativo del radio button en los selectores de navegacion */
div[role="radiogroup"] label > div:first-child,
div[role="radiogroup"] label > span:first-child {{
    display: none !important;
}}

div[role="radiogroup"] input[type="radio"] {{
    appearance: none !important;
    -webkit-appearance: none !important;
    position: absolute !important;
    opacity: 0 !important;
    width: 0 !important;
    height: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    pointer-events: none !important;
}}

section[data-testid="stSidebar"] {{
    background-color: {estilo["color_fondo_sidebar"]} !important;
    border-right: 1px solid {estilo["color_borde_tarjetas"]} !important;
}}

section[data-testid="stSidebar"][aria-expanded="true"],
section[data-testid="stSidebar"][data-collapsed="false"] {{
    width: {estilo["ancho_menu_lateral"]} !important;
    min-width: {estilo["ancho_menu_lateral"]} !important;
    max-width: {estilo["ancho_menu_lateral"]} !important;
}}

section[data-testid="stSidebar"] [data-testid="stSidebarContent"],
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"],
section[data-testid="stSidebar"] .block-container {{
    padding-left: 1px !important;
    padding-right: 1px !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] {{
    gap: 15px !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label {{
    width: 100% !important;
    padding: 10px 6px !important;
    border-radius: 24px !important;
    margin: 0 !important;
    cursor: pointer !important;
    transition: all 0.18s ease-in-out !important;
    border: 1px solid transparent !important;
    background-color: transparent !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
    background-color: {estilo["color_fondo_menu_hover"]} !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label,
section[data-testid="stSidebar"] div[role="radiogroup"] label p,
section[data-testid="stSidebar"] div[role="radiogroup"] label span,
section[data-testid="stSidebar"] div[role="radiogroup"] label div {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 9px !important;
    font-weight: 600 !important;
    color: {estilo["color_tinta"]} !important;
    margin: 0 !important;
    word-break: normal !important;
    overflow-wrap: normal !important;
    white-space: normal !important;
    line-height: 1.35 !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {{
    background-color: {estilo["color_acento_menu"]} !important;
    box-shadow: 0 4px 12px rgba(46, 107, 138, 0.22) !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked),
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p,
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) span,
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) div {{
    color: {estilo["color_texto_menu_activo"]} !important;
    font-weight: 600 !important;
}}

/* Barra horizontal de pildoras centrada dentro del area principal */
.block-container [data-testid="stElementContainer"]:has(div[role="radiogroup"]),
.block-container .stRadio,
.block-container [data-testid="stRadio"],
.block-container [data-testid="stRadio"] > div {{
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    width: 100% !important;
    margin: 0 !important;
    padding-top: 8px !important;
    min-height: 0 !important;
}}

.block-container div[role="radiogroup"] {{
    align-items: center !important;
    background-color: #FFFFFF !important;
    border: 2px solid {estilo["color_azul_clinico"]} !important;
    padding: 4px !important;
    border-radius: 24px !important;
    display: inline-flex !important;
    flex-direction: row !important;
    flex-wrap: wrap !important;
    justify-content: center !important;
    gap: 8px !important;
    margin: 0 auto 0px auto !important;
    width: fit-content !important;
}}

.block-container div[role="radiogroup"] label {{
    display: inline-flex !important;
    justify-content: center !important;
    align-items: center !important;
    padding: 6px 22px !important;
    border-radius: 20px !important;
    margin: 4px !important;
    cursor: pointer !important;
    transition: all 0.18s ease-in-out !important;
    background-color: transparent !important;
}}

.block-container div[role="radiogroup"] label:hover {{
    background-color: {estilo["color_fondo_menu_hover"]} !important;
}}

.block-container div[role="radiogroup"] label > div:last-child,
.block-container div[role="radiogroup"] label [data-testid="stMarkdownContainer"] {{
    padding: 0 !important;
    margin: 0 !important;
}}

.block-container div[role="radiogroup"] label p {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_barra_horizontal"]} !important;
    font-weight: 500 !important;
    text-align: center !important;
    color: {estilo["color_tinta"]} !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.2 !important;
}}

.block-container div[role="radiogroup"] label:has(input:checked) {{
    background-color: {estilo["color_azul_clinico"]} !important;
    box-shadow: 0 3px 10px rgba(12, 35, 64, 0.16) !important;
}}

.block-container div[role="radiogroup"] label:has(input:checked) p {{
    color: #FFFFFF !important;
    font-weight: 600 !important;
}}

[data-testid="stHeaderActionElements"],
h1 a, h2 a, h3 a,
.stRadio [data-testid="stWidgetLabel"],
[data-testid="stRadio"] [data-testid="stWidgetLabel"] {{
    display: none !important;
}}

h1, [data-testid="stHeadingWithActionElements"] h1, [data-testid="stHeading"] h1 {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_titulo_principal"]} !important;
    font-weight: 600 !important;
    letter-spacing: -0.025em !important;
    color: {estilo["color_titulo_principal"]} !important;
    text-align: {estilo["alineacion_titulo_principal"]} !important;
    width: 100% !important;
    padding-bottom: 0.2rem !important;
    margin-bottom: 0 !important;
}}

h2, [data-testid="stHeadingWithActionElements"] h2, [data-testid="stHeading"] h2 {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_encabezado_seccion"]} !important;
    font-weight: 600 !important;
    letter-spacing: 0.01em !important;
    color: {estilo["color_encabezado_seccion"]} !important;
    text-align: {estilo["alineacion_encabezado_seccion"]} !important;
    width: 100% !important;
    padding-bottom: 0.8rem !important;
    margin-bottom: 0 !important;
}}

h3, [data-testid="stHeadingWithActionElements"] h3, [data-testid="stHeading"] h3 {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 30px !important;
    font-weight: 500 !important;
    letter-spacing: -0.01em !important;
    color: {estilo["color_subtitulo"]} !important;
    text-align: {estilo["alineacion_subtitulo"]} !important;
    width: 100% !important;
    padding-bottom: 0.2rem !important;
    margin-bottom: 0 !important;
}}

p, li {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_texto_general"]} !important;
    color: {estilo["color_texto_general"]} !important;
    margin-top: 5px !important;
    margin-bottom: 5px !important;
    letter-spacing: 0.01em !important;
    line-height: 1.55 !important;
}}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_etiqueta_caption"]} !important;
    margin-top: 2px !important;
    margin-bottom: 0px !important;
    line-height: 1.35 !important;
}}

div[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: {estilo["color_fondo_tarjetas"]} !important;
    border: 1px solid {estilo["color_borde_tarjetas"]} !important;
    border-radius: {estilo["radio_borde_tarjetas"]} !important;
    padding: 22px 26px !important;
    box-shadow: 0 4px 18px rgba(12, 35, 64, 0.04) !important;
    margin-bottom: 16px !important;
}}

.tarjeta-bento {{
    border-radius: {estilo["radio_borde_tarjetas"]};
    padding: 16px 26px 18px 26px;
    margin-top: 8px !important;
    margin-bottom: 18px;
    box-shadow: 0 4px 16px rgba(12, 35, 64, 0.04);
    height: 100%;
}}

.tarjeta-blanca {{
    background-color: {estilo["color_fondo_tarjetas"]};
    border: 1px solid {estilo["color_borde_tarjetas"]};
    color: {estilo["color_tinta"]};
}}

.tarjeta-superficie {{
    background-color: {estilo["color_superficie_suave"]};
    border: 1px solid #C5D9EA;
    margin-top: 0.9rem;
    margin-bottom: 1.5rem;
    color: {estilo["color_tinta"]};
}}

.tarjeta-clinica {{
    background-color: {estilo["color_azul_clinico"]};
    color: #FFFFFF !important;
    border: none;
}}

.tarjeta-clinica h3, .tarjeta-clinica p, .tarjeta-clinica div, .tarjeta-clinica span {{
    color: #FFFFFF !important;
}}

.tarjeta-rosa-alerta {{
    background-color: {estilo["color_superficie_rosa"]};
    border: 1px solid #E5C5CF;
    color: {estilo["color_tinta"]};
}}

.pildora {{
    display: inline-block;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 16px;
    font-weight: 500;
    line-height: 1.4;
    margin-right: 6px;
}}

.pildora-oscura {{
    background-color: {estilo["color_tinta"]};
    color: #FFFFFF !important;
}}

.pildora-clinica {{
    background-color: {estilo["color_azul_clinico"]};
    color: #FFFFFF !important;
}}

.pildora-blanca {{
    background-color: rgba(255, 255, 255, 0.9);
    color: {estilo["color_tinta"]} !important;
}}

.pildora-rosa {{
    background-color: {estilo["color_rosa_apagado"]};
    color: #FFFFFF !important;
}}

.pildora-suave {{
    background-color: {estilo["color_superficie_suave"]};
    color: {estilo["color_tinta"]} !important;
}}

.guia-lectura-grafico {{
    background-color: {estilo["color_fondo_pagina"]};
    border: 1px solid {estilo["color_borde_tarjetas"]};
    border-radius: 18px;
    padding: 16px 22px;
    margin-top: 14px;
}}
.guia-lectura-grafico ul {{
    margin: 4px 0 0 0 !important;
    padding-left: 20px !important;
}}

.guia-lectura-grafico li {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 16px !important;
    color: {estilo["color_tinta"]} !important;
    line-height: 1.5 !important;
    margin-top: 4px !important;
    margin-bottom: 4px !important;
}}
</style>"""
    st.markdown(bloque_css, unsafe_allow_html=True)
