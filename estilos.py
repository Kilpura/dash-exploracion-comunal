import streamlit as st

PALETA_ELEGIDA = "mirada_social"

PALETAS_PREDEFINIDAS = {
    "mirada_social": {
        "color_fondo_pagina": "#ECE6DA",
        "color_superficie_suave": "#D0C5F4",
        "color_cobalto": "#184FE0",
        "color_azul_real": "#1747BB",
        "color_azul_claro": "#227CE4",
        "color_tinta": "#0A090C",
        "color_crema": "#ECE6DA",
        "color_crema_clara": "#FAF7F2",
        "color_fondo_sidebar": "#F5F0E6",
        "color_fondo_tarjetas": "#FAF7F2",
        "color_borde_tarjetas": "#D6CFC1",
        "color_titulo_principal": "#0A090C",
        "color_encabezado_seccion": "#0A090C",
        "color_subtitulo": "#1747BB",
        "color_texto_general": "#0A090C",
        "color_acento_menu": "#184FE0",
        "color_texto_menu_activo": "#FAF7F2",
        "color_fondo_menu_hover": "#D0C5F4",
        "color_grafico_primario": "#184FE0",
        "color_grafico_secundario": "#227CE4",
        "color_reticula_grafico": "rgba(208, 197, 244, 0.55)",
    },
}

paleta_base = PALETAS_PREDEFINIDAS[PALETA_ELEGIDA]

CONFIGURACION_ESTILO = {
    "familia_fuente": '"Space Grotesk", ui-sans-serif, system-ui, sans-serif',
    "familia_fuente_pixel": '"Pixelify Sans", "Space Grotesk", sans-serif',
    "familia_fuente_script": '"Pinyon Script", Georgia, serif',
    "tamano_titulo_principal": "48px",
    "tamano_encabezado_seccion": "40px",
    "tamano_subtitulo": "26px",
    "tamano_texto_general": "18px",
    "tamano_etiqueta_caption": "14px",
    "tamano_menu_lateral": "11px",
    "tamano_barra_horizontal": "10px",
    "ancho_menu_lateral": "110px",
    "separacion_columnas": "32px",
    "radio_borde_tarjetas": "20px",
    "alineacion_titulo_principal": "left",
    "alineacion_encabezado_seccion": "left",
    "alineacion_subtitulo": "left",
    "color_fondo_pagina": paleta_base["color_fondo_pagina"],
    "color_superficie_suave": paleta_base["color_superficie_suave"],
    "color_cobalto": paleta_base["color_cobalto"],
    "color_azul_real": paleta_base["color_azul_real"],
    "color_azul_claro": paleta_base["color_azul_claro"],
    "color_tinta": paleta_base["color_tinta"],
    "color_crema": paleta_base["color_crema"],
    "color_crema_clara": paleta_base["color_crema_clara"],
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
    "color_reticula_grafico": paleta_base["color_reticula_grafico"],
    "plantilla_plotly": "plotly_white",
}


def aplicar_estilos_dashboard():
    """Inyecta la identidad visual Mirada Social con paleta cobalto, lavanda, crema y tinta."""
    estilo = CONFIGURACION_ESTILO

    bloque_css = f"""<style>
@import url('https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@500;600;700&family=Pinyon+Script&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {{
    --font-sans: {estilo["familia_fuente"]};
    --font-pixel: {estilo["familia_fuente_pixel"]};
    --font-script: {estilo["familia_fuente_script"]};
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
    border: 1.5px solid {estilo["color_tinta"]} !important;
    border-radius: 10px !important;
}}

html, body, .stApp, [data-testid="stAppViewContainer"] {{
    background-color: {estilo["color_fondo_pagina"]} !important;
    font-family: {estilo["familia_fuente"]} !important;
    color: {estilo["color_texto_general"]} !important;
}}

.block-container,
[data-testid="stMainBlockContainer"] {{
    padding-top: 1.2rem !important;
    padding-bottom: 2.5rem !important;
    padding-left: 4.5rem !important;
    padding-right: 4.5rem !important;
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
    border-right: 1.5px solid {estilo["color_tinta"]} !important;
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
    box-sizing: border-box !important;
    max-width: 100% !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] {{
    gap: 10px !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label {{
    width: 100% !important;
    box-sizing: border-box !important;
    padding: 8px 1px !important;
    border-radius: 14px !important;
    margin: 0 !important;
    cursor: pointer !important;
    transition: all 0.18s ease-in-out !important;
    border: 1.5px solid transparent !important;
    background-color: transparent !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {{
    background-color: {estilo["color_fondo_menu_hover"]} !important;
    border-color: {estilo["color_tinta"]} !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label,
section[data-testid="stSidebar"] div[role="radiogroup"] label p,
section[data-testid="stSidebar"] div[role="radiogroup"] label span,
section[data-testid="stSidebar"] div[role="radiogroup"] label div {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_menu_lateral"]} !important;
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
    border-color: {estilo["color_tinta"]} !important;
    box-shadow: 2px 2px 0px {estilo["color_tinta"]} !important;
}}

section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked),
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p,
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) span,
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) div {{
    color: {estilo["color_texto_menu_activo"]} !important;
    font-weight: 600 !important;
}}

/* Firma pixel en el menu lateral izquierdo */
.firma-sidebar {{
    padding: 8px 4px 18px 4px;
    border-bottom: 1.5px solid {estilo["color_tinta"]};
    margin-bottom: 16px;
}}

.firma-sidebar-titulo {{
    font-family: {estilo["familia_fuente_pixel"]} !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    color: {estilo["color_cobalto"]} !important;
    line-height: 1.05 !important;
    letter-spacing: 0.02em !important;
}}

/* Portada editorial superior con trama de puntos cobalto lejos del cuerpo de texto */
.banner-editorial {{
    background-color: {estilo["color_cobalto"]};
    background-image: radial-gradient(rgba(236, 230, 218, 0.24) 1.5px, transparent 1.5px);
    background-size: 16px 16px;
    border: 1.5px solid {estilo["color_tinta"]};
    border-radius: 22px;
    overflow: hidden;
    margin-bottom: 14px;
    display: inline-flex;
    width: fit-content;
    max-width: 100%;
    box-shadow: 5px 5px 0px {estilo["color_tinta"]};
}}

.banner-editorial-cuerpo {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 18px;
    padding: 8px 20px 8px 20px;
}}

.banner-marca-pixel {{
    font-family: {estilo["familia_fuente_pixel"]} !important;
    font-size: 17.7px !important;
    font-weight: 500 !important;
    color: {estilo["color_crema"]} !important;
    line-height: 1 !important;
    letter-spacing: 0.04em !important;
}}
.banner-descripcion {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 15px !important;
    font-weight: 500 !important;
    color: {estilo["color_crema"]} !important;
    margin-top: 8px !important;
    letter-spacing: 0.01em !important;
}}

.ventana-firma {{
    background-color: {estilo["color_crema"]};
    border: 1.5px solid {estilo["color_tinta"]};
    border-radius: 8px;
    min-width: 240px;
    box-shadow: 4px 4px 0px {estilo["color_tinta"]};
    overflow: hidden;
}}

.ventana-firma-barra {{
    background-color: {estilo["color_azul_real"]};
    color: {estilo["color_crema_clara"]} !important;
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 10px !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    padding: 3px 10px;
    border-bottom: 1.5px solid {estilo["color_tinta"]};
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.ventana-firma-contenido {{
    padding: 6px 12px;
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    color: {estilo["color_tinta"]} !important;
}}

.cinta-tinta {{
    background-color: {estilo["color_tinta"]};
    color: {estilo["color_crema"]} !important;
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 11px !important;
    font-weight: 600 !important;
    letter-spacing: 0.12em !important;
    text-transform: uppercase;
    padding: 7px 28px;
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
    padding-top: 6px !important;
    min-height: 0 !important;
}}

.block-container div[role="radiogroup"] {{
    align-items: center !important;
    background-color: {estilo["color_crema_clara"]} !important;
    border: 1.5px solid {estilo["color_tinta"]} !important;
    padding: 4px !important;
    border-radius: 18px !important;
    display: inline-flex !important;
    flex-direction: row !important;
    flex-wrap: wrap !important;
    justify-content: center !important;
    gap: 6px !important;
    margin: 0 auto 8px auto !important;
    width: fit-content !important;
    box-shadow: 3px 3px 0px {estilo["color_tinta"]} !important;
}}

.block-container div[role="radiogroup"] label {{
    display: inline-flex !important;
    justify-content: center !important;
    align-items: center !important;
    padding: 6px 18px !important;
    border-radius: 13px !important;
    margin: 2px !important;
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
    font-weight: 600 !important;
    text-align: center !important;
    color: {estilo["color_tinta"]} !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.2 !important;
}}

.block-container div[role="radiogroup"] label:has(input:checked) {{
    background-color: {estilo["color_cobalto"]} !important;
}}

.block-container div[role="radiogroup"] label:has(input:checked) p {{
    color: {estilo["color_crema_clara"]} !important;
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
    font-weight: 700 !important;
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
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
    color: {estilo["color_encabezado_seccion"]} !important;
    text-align: {estilo["alineacion_encabezado_seccion"]} !important;
    width: 100% !important;
    padding-bottom: 1.5rem !important;
    margin-bottom: 0 !important;
}}

h3, [data-testid="stHeadingWithActionElements"] h3, [data-testid="stHeading"] h3 {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: {estilo["tamano_subtitulo"]} !important;
    font-weight: 700 !important;
    letter-spacing: -0.015em !important;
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
    border: 1.5px solid {estilo["color_borde_tarjetas"]} !important;
    border-radius: {estilo["radio_borde_tarjetas"]} !important;
    padding: 22px 26px !important;
    box-shadow: 0 4px 16px rgba(10, 9, 12, 0.05) !important;
    margin-bottom: 18px !important;
}}

.tarjeta-bento {{
    border-radius: {estilo["radio_borde_tarjetas"]};
    padding: 16px 24px 18px 24px;
    margin-top: 6px !important;
    margin-bottom: 18px;
    height: 100%;
}}

.tarjeta-blanca {{
    background-color: {estilo["color_fondo_tarjetas"]};
    border: 1.5px solid {estilo["color_borde_tarjetas"]};
    color: {estilo["color_tinta"]};
}}

.tarjeta-superficie {{
    background-color: {estilo["color_superficie_suave"]};
    border: 1.5px solid {estilo["color_tinta"]};
    margin-top: 0.5rem;
    margin-bottom: 1.5rem;
    color: {estilo["color_tinta"]};
    box-shadow: 4px 4px 0px {estilo["color_tinta"]};
}}

.tarjeta-clinica {{
    background-color: {estilo["color_cobalto"]};
    color: {estilo["color_crema_clara"]} !important;
    border: 1.5px solid {estilo["color_tinta"]};
}}

.tarjeta-clinica h3, .tarjeta-clinica p, .tarjeta-clinica div, .tarjeta-clinica span {{
    color: {estilo["color_crema_clara"]} !important;
}}

.pildora {{
    display: inline-block;
    padding: 4px 12px;
    border-radius: 999px;
    font-family: {estilo["familia_fuente_pixel"]} !important;
    font-size: 14px !important;
    font-weight: 600;
    line-height: 1.3;
    letter-spacing: 0.03em;
    margin-right: 6px;
    border: 1.5px solid {estilo["color_tinta"]};
}}

.pildora-oscura {{
    background-color: {estilo["color_tinta"]};
    color: {estilo["color_crema_clara"]} !important;
}}

.pildora-clinica {{
    background-color: {estilo["color_cobalto"]};
    color: {estilo["color_crema_clara"]} !important;
}}

.pildora-blanca {{
    background-color: {estilo["color_crema_clara"]};
    color: {estilo["color_tinta"]} !important;
}}

.pildora-rosa {{
    background-color: {estilo["color_tinta"]};
    color: {estilo["color_crema"]} !important;
}}

.pildora-suave {{
    background-color: {estilo["color_azul_claro"]};
    color: {estilo["color_crema_clara"]} !important;
}}

.guia-lectura-grafico {{
    background-color: rgba(208, 197, 244, 0.35);
    border: 1.5px solid {estilo["color_superficie_suave"]};
    border-left: 4px solid {estilo["color_cobalto"]};
    border-radius: 14px;
    padding: 14px 20px;
    margin-top: 14px;
}}

.guia-lectura-grafico ul {{
    margin: 2px 0 0 0 !important;
    padding-left: 20px !important;
}}

.guia-lectura-grafico li {{
    font-family: {estilo["familia_fuente"]} !important;
    font-size: 15px !important;
    color: {estilo["color_tinta"]} !important;
    line-height: 1.5 !important;
    margin-top: 4px !important;
    margin-bottom: 4px !important;
}}
</style>"""
    st.markdown(bloque_css, unsafe_allow_html=True)
