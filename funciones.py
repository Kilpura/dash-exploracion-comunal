import json
from pathlib import Path
import plotly.graph_objects as go
import streamlit as st
from estilos import CONFIGURACION_ESTILO

RUTA_NOTEBOOK = (
    Path(__file__).resolve().parent / "analisis_scrap_corregido (1).ipynb"
)


@st.cache_data
def cargar_graficos_plotly():
    """Lee el notebook y extrae los graficos interactivos de Plotly con el estilo del dashboard."""
    with open(RUTA_NOTEBOOK, "r", encoding="utf-8") as archivo:
        contenido_notebook = json.load(archivo)

    estilo = CONFIGURACION_ESTILO
    lista_graficos = []

    for numero_celda, celda in enumerate(contenido_notebook.get("cells", [])):
        if numero_celda in (88, 90):
            continue

        for salida in celda.get("outputs", []):
            datos_salida = salida.get("data", {})

            if "application/vnd.plotly.v1+json" not in datos_salida:
                continue

            especificacion = datos_salida["application/vnd.plotly.v1+json"]
            # Quitar plantilla y mapbox heredados del notebook para compatibilidad con versiones nuevas de Plotly
            disenio_limpio = {
                clave: valor
                for clave, valor in especificacion.get("layout", {}).items()
                if clave not in ("template", "mapbox")
            }
            figura = go.Figure(
                data=especificacion.get("data", []),
                layout=disenio_limpio,
                skip_invalid=True,
            )

            titulo_grafico = ""
            if figura.layout.title and figura.layout.title.text:
                titulo_grafico = figura.layout.title.text
            else:
                titulo_grafico = f"Grafico de celda {numero_celda}"

            figura.update_layout(
                template=estilo["plantilla_plotly"],
                font=dict(
                    family=estilo["familia_fuente"],
                    color=estilo["color_tinta"],
                ),
                paper_bgcolor=estilo["color_fondo_tarjetas"],
                plot_bgcolor=estilo["color_fondo_tarjetas"],
                autosize=True,
            )

            # Aplicar reticula suave del branding en graficos con ejes cartesianos
            if not any(traza.type in ("choroplethmap", "scattermap") for traza in figura.data):
                figura.update_xaxes(
                    gridcolor=estilo["color_reticula_grafico"],
                    zerolinecolor=estilo["color_tinta"],
                )
                figura.update_yaxes(
                    gridcolor=estilo["color_reticula_grafico"],
                    zerolinecolor=estilo["color_tinta"],
                )

            # Usar azul cobalto de firma en las barras positivas del ranking poblacional
            if numero_celda == 55:
                for traza in figura.data:
                    if traza.name == "Crecimiento":
                        traza.marker.color = estilo["color_grafico_primario"]

            # Anclar los botones a la izquierda y arriba del mapa para evitar que desplacen el lienzo
            if figura.layout.updatemenus:
                for botonera in figura.layout.updatemenus:
                    botonera.x = 0
                    botonera.xanchor = "left"
                    botonera.y = 1.02
                    botonera.yanchor = "bottom"

                    botones_actuales = list(botonera.buttons)
                    if (
                        len(botones_actuales) >= 2
                        and "2024" in botones_actuales[0].label
                        and "2017" in botones_actuales[1].label
                    ):
                        botones_ordenados = [
                            botones_actuales[1],
                            botones_actuales[0],
                            *botones_actuales[2:],
                        ]
                        botonera.buttons = botones_ordenados
                        botonera.active = 0

                        visibilidad_inicial = botones_ordenados[0].args[0].get("visible", [])
                        for indice_traza, es_visible in enumerate(visibilidad_inicial):
                            if indice_traza < len(figura.data):
                                figura.data[indice_traza].visible = es_visible

                figura.update_layout(
                    margin=dict(t=115, l=0, r=0, b=0),
                    title=dict(
                        x=0,
                        xanchor="left",
                        y=0.98,
                        yref="container",
                        yanchor="top",
                        font=dict(size=15),
                    ),
                )

            lista_graficos.append({
                "titulo": titulo_grafico,
                "celda": numero_celda,
                "figura": figura,
            })

    return lista_graficos


def mostrar_guia_lectura(puntos_guia):
    """Muestra una caja didactica debajo del grafico explicando como interpretar sus elementos visuales."""
    if not puntos_guia:
        return

    elementos_lista = "".join(f"<li>{punto}</li>" for punto in puntos_guia)
    html_guia = f"""
    <div class="guia-lectura-grafico">
        <ul>{elementos_lista}</ul>
    </div>
    """
    st.markdown(html_guia, unsafe_allow_html=True)


def mostrar_bloque_grafico(
    titulo_grafico,
    descripcion_previa,
    figura_plotly,
    guia_lectura=None,
):
    """Presenta un grafico interactivo de Plotly dentro de una tarjeta Bento redondeada."""
    with st.container(border=False):
        st.subheader(titulo_grafico)
        if descripcion_previa:
            st.markdown(descripcion_previa)
        st.plotly_chart(figura_plotly, width="stretch")
        if guia_lectura:
            mostrar_guia_lectura(guia_lectura)
