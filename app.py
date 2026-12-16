import importlib
import streamlit as st
import estilos
import funciones
import vistas

importlib.reload(estilos)
importlib.reload(funciones)
importlib.reload(vistas)

st.set_page_config(
    page_title="Análisis Medio Físico - Expansión Urbana e Infraestructura",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

estilos.aplicar_estilos_dashboard()

with st.sidebar:
    st.markdown(
        """
        <div style="padding: 10px 6px 20px 6px;">
            <div style="font-size: 15px; font-weight: 700; letter-spacing: -0.03em; color: #0C2340;">
                CENSOS
                OSM
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    opciones_menu = [
        "Población y Viviendas",
        "Mapas Territoriales",
    ]

    seccion_seleccionada = st.radio(
        "Seleccione una vista",
        opciones_menu,
        label_visibility="collapsed",
    )

st.markdown(
    """
    <div style="display: flex; justify-content: space-between; align-items: left; margin-bottom: 3px; flex-wrap: wrap; gap: 12px;">
        <div>
            <div style="font-size: 20px; font-weight: 600; letter-spacing: 0.04em; color: #6D7B8C; line-height: 1.15; margin-bottom: 30px;">
                Exploración y Análisis con Datos INE, OpenStreetMap y SUBDERE
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if seccion_seleccionada == "Población y Viviendas":
    vistas.renderizar_vista_poblacion_viviendas()
elif seccion_seleccionada == "Mapas Territoriales":
    vistas.renderizar_vista_mapas_territoriales()
