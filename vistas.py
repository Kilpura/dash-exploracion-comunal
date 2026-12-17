import streamlit as st
from funciones import (
    cargar_graficos_plotly,
    mostrar_bloque_grafico,
    mostrar_guia_lectura,
)


def renderizar_vista_poblacion_viviendas():
    """Renderiza los graficos de crecimiento poblacional, viviendas y hogares."""
    graficos = cargar_graficos_plotly()

    st.header("Crecimiento Urbano y Viviendas (2017 - 2024)")

    st.markdown(
        """
        <div class="tarjeta-bento tarjeta-superficie">
            <div>
                <span class="pildora pildora-clinica">INE 2017 - 2024</span>
                <span class="pildora pildora-blanca">OpenStreetMap</span>
                <span class="pildora pildora-suave">SUBDERE</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    mostrar_bloque_grafico(
        titulo_grafico="Comunas Urbanas de Mayor Crecimiento y Caída Poblacional",
        descripcion_previa=(
            "Para que los porcentajes de comunas pequeñas no dominen el ranking por cambios pequeños en sus conteos, "
            "el gráfico conserva comunas que tenían al menos **50.000 personas** en el área urbana en **2017**."
        ),
        figura_plotly=graficos[0]["figura"],
        guia_lectura=[
            "<strong>Qué representa cada barra:</strong> cada barra horizontal corresponde a una comuna urbana y muestra cuánto cambió su población en porcentaje entre 2017 y 2024.",
            "<strong>Por qué cambian de color y dirección:</strong> las barras <strong>azules</strong> apuntan a la derecha de la línea negra (0%) e indican comunas que ganaron población, las barras <strong>rojas</strong> apuntan a la izquierda e indican comunas que perdieron habitantes.",
        ],
    )

    mostrar_bloque_grafico(
        titulo_grafico="Crecimiento de Población Urbana vs. Viviendas Urbanas",
        descripcion_previa=(
            "La diagonal indica que ambas tasas son iguales: un punto sobre ella tiene un crecimiento porcentual "
            "de viviendas mayor que el poblacional; debajo, ocurre lo contrario."
        ),
        figura_plotly=graficos[1]["figura"],
        guia_lectura=[
            "<strong>Qué representa cada círculo:</strong> cada círculo es una comuna urbana del país. Mientras más a la <strong>derecha</strong> está, más creció su población; mientras más <strong>arriba</strong> está, más crecieron sus viviendas. El tamaño del círculo depende de la población urbana total, los círculos más grandes son comunas con más habitantes.",
            "<strong>Por qué cambia el color:</strong> el color depende del porcentaje de departamentos que hay en la comuna en 2024 (tonos morados indican pocos departamentos; tonos verdes y amarillos indican una proporción alta de departamentos).",
            "<strong>Cómo leer la línea punteada:</strong> los círculos sobre la línea diagonal construyeron viviendas más rápido que su crecimiento poblacional, los que quedan debajo crecieron más en población que en viviendas.",
            "Estación Central de color verde ubicada encima de la diagonal indica que tiene una proporción alta de departamentos, que creció por sobre su población."
        ],
    )

    with st.container(border=False):
        st.subheader("Hogares y Viviendas por Región (2017 - 2024)")
        st.markdown(
            "Una vivienda es el espacio físico y un hogar es el grupo de personas que vive junto y comparte gastos. "
            "Los ejes muestran el aumento absoluto de cada uno entre censos: sobre la diagonal aumentaron más las viviendas, "
            "debajo de ella, aumentaron más los hogares."
        )

        mapa_regiones = {
            "Región de Coquimbo": graficos[2]["figura"],
            "Región Metropolitana": graficos[3]["figura"],
            "Región de Los Lagos": graficos[4]["figura"],
        }

        region_elegida = st.radio(
            "Seleccione la región",
            list(mapa_regiones.keys()),
            horizontal=True,
            label_visibility="collapsed",
        )

        st.plotly_chart(mapa_regiones[region_elegida], width="stretch")

        mostrar_guia_lectura([
            f"<strong>Qué representa cada círculo:</strong> cada círculo es una comuna urbana. Su posición horizontal muestra cuántos hogares nuevos se sumaron y su posición vertical muestra cuántas viviendas nuevas se agregaron entre 2017 y 2024. El tamaño del círculo depende de cuántos hogares urbanos tiene en total, donde círculos más grandes concentran más hogares",
            "<strong>Por qué cambia el color:</strong> el color (de amarillo claro a rojo oscuro) depende del porcentaje de viviendas no ocupadas en 2024, tonos amarillos tienen pocas viviendas sin uso permanente y tonos rojos tienen una proporción mayor.",
            "<strong>Cómo leer la línea punteada negra:</strong> si el círculo está sobre la línea, se sumaron más viviendas que hogares; si está debajo, aumentaron más los hogares que las viviendas.",
            "Vease en la región metropolitana la comuna de Santiago en color rojo por encima de la diagonal que indica un crecimiento de viviendas no ocupadas, a pesar del crecimiento de hogares."
        ])


def renderizar_vista_mapas_territoriales():
    """Renderiza los mapas interactivos de densidad poblacional y puntos de interes OSM."""
    graficos = cargar_graficos_plotly()

    st.header("Equipamiento OSM y Cambio Demográfico en la RM")

    st.markdown(
        """
        <div class="tarjeta-bento tarjeta-superficie">
            <div style="margin-bottom: 10px;">
                <span class="pildora pildora-clinica">Nota metodológica</span>
                <span class="pildora pildora-rosa">Índice exploratorio</span>
            </div>
            <p style="margin-bottom: 0;">
                El índice combina el crecimiento poblacional urbano con la baja cantidad de puntos de interés en cinco grupos
                (salud, educación, comercio cotidiano, cafés y restaurantes, y recreación) por cada 10.000 habitantes en 2024.
                Las fotos de OpenStreetMap muestran cambios en sus registros cartográficos y por sí solas no confirman cuándo se construyó una obra.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    mostrar_bloque_grafico(
        titulo_grafico="Región Metropolitana: Presión Demográfica vs. Dotación OSM (2024)",
        descripcion_previa=(
            "Mapa comunal del índice exploratorio en la Región Metropolitana para facilitar la lectura de las comunas "
            "con mayor presión demográfica relativa frente a su dotación registrada."
        ),
        figura_plotly=graficos[5]["figura"],
        guia_lectura=[
            "<strong>Qué se ve en el mapa:</strong> cada figura delimitada sobre el mapa corresponde a una comuna de la Región Metropolitana.",
            "<strong>Por qué cambia el color de cada comuna:</strong> el color va de amarillo claro a rojo oscuro según el índice de presión (de 0 a 100 en la barra derecha). Los tonos <strong>amarillos</strong> muestran comunas con menor presión relativa; los tonos <strong>naranja y rojo oscuro</strong> muestran comunas donde creció mucho la población urbana pero hay pocos puntos de equipamiento por habitante.",
            "<strong>Qué pasa al acercar el cursor:</strong> al pasar el puntero sobre cualquier comuna verás su variación de población, variación de viviendas, población en 2024 y la cantidad de equipamiento y vías por habitante.",
        ],
    )

    with st.container(border=False):
        st.subheader("Cambio Poblacional Comunal y Puntos de Interés en la RM")
        st.markdown(
            "Mapas interactivos que combinan el cambio de densidad poblacional comunal (INE) "
            "con puntos de interés seleccionados de OpenStreetMap en **2017** y **2024**."
        )

        mapa_categorias_rm = {
            "Cafés": graficos[6]["figura"],
            "Parques": graficos[7]["figura"],
            "Centros de Salud": graficos[8]["figura"],
        }

        categoria_elegida = st.radio(
            "Seleccione la categoría de puntos de interés",
            list(mapa_categorias_rm.keys()),
            horizontal=True,
            label_visibility="collapsed",
        )

        st.plotly_chart(mapa_categorias_rm[categoria_elegida], width="stretch")

        color_puntos_2024 = "naranjas" if categoria_elegida == "Cafés" else "rojos"
        mostrar_guia_lectura([
            "<strong>Qué muestra el color del mapa (fondo):</strong> cada comuna se pinta según cuánto cambió su densidad poblacional (habitantes por kilómetro cuadrado) entre 2017 y 2024. Los tonos <strong>rojos</strong> indican comunas donde bajó la densidad, el blanco cercano a 0 indica poco cambio y los tonos <strong>azules</strong> indican comunas donde aumentó la densidad.",
            f"<strong>Qué muestra cada punto pequeño:</strong> cada círculo sobre el mapa es un registro individual de <strong>{categoria_elegida}</strong> en OpenStreetMap. Los puntos <strong>{color_puntos_2024}</strong> muestran los lugares registrados en 2024 y los puntos <strong>gris oscuro</strong> los registrados en 2017.",
            "<strong>Cómo usar los botones de arriba del mapa:</strong> puedes cambiar entre ver solo 2017, ver solo 2024 o ver ambos años superpuestos para notar en qué sectores se concentran los registros.",
        ])
