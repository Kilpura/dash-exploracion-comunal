import importlib
import streamlit as st
import estilos
import funciones
import vistas

importlib.reload(estilos)
importlib.reload(funciones)
importlib.reload(vistas)

st.set_page_config(
    page_title="Análisis Valentina Belén Valdivia",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

estilos.aplicar_estilos_dashboard()

with st.sidebar:
    st.markdown(
        """
        <div class="firma-sidebar">
            <div class="firma-sidebar-titulo">CENSOS<br>OSM</div>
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
    <div class="banner-editorial">
        <div class="banner-editorial-cuerpo">
            <div>
                <div>
                    <span class="banner-marca-pixel">Visualizaciones con Datopia: Censos y OSM</span>
                </div>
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
