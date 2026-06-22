
import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================

st.set_page_config(
    page_title="Dashboard Zomato",
    layout="wide"
)

# ============================================================
# CARGA DE DATOS
# ============================================================

@st.cache_data
def cargar_datos():
    df = pd.read_csv("zomato_limpio_final.csv")
    df.columns = df.columns.str.strip()
    return df

df = cargar_datos()

# ============================================================
# DETECCIÓN AUTOMÁTICA DE COLUMNAS
# ============================================================

def buscar_columna(palabras_clave):
    for col in df.columns:
        if any(palabra in col.lower() for palabra in palabras_clave):
            return col
    return None

col_restaurante = buscar_columna(["restaurant name", "name"])
col_ciudad = buscar_columna(["city"])
col_localidad = buscar_columna(["locality", "location"])
col_cocina = buscar_columna(["cuisines"])
col_rating = buscar_columna(["aggregate rating", "rate", "rating"])
col_votos = buscar_columna(["votes", "vote"])
col_costo = buscar_columna(["average cost", "cost", "approx"])
col_online = buscar_columna(["online"])
col_reserva = buscar_columna(["table booking", "book table", "book"])
col_alto = "alto_desempeno" if "alto_desempeno" in df.columns else None
col_nivel_costo = "nivel_costo" if "nivel_costo" in df.columns else None

# ============================================================
# TÍTULO
# ============================================================

st.title("Dashboard Analítico de Restaurantes - Zomato")

st.markdown("""
Este dashboard permite explorar el desempeño de restaurantes registrados en Zomato,
considerando variables como rating, votos, costo promedio, ubicación, pedido online,
reserva de mesa y alto desempeño.
""")

# ============================================================
# FILTROS
# ============================================================

st.sidebar.header("Filtros")

df_filtrado = df.copy()

if col_ciudad:
    ciudades = sorted(df[col_ciudad].dropna().astype(str).unique())
    ciudad_sel = st.sidebar.multiselect("Ciudad", ciudades, default=ciudades[:5])
    if ciudad_sel:
        df_filtrado = df_filtrado[df_filtrado[col_ciudad].astype(str).isin(ciudad_sel)]

if col_nivel_costo:
    niveles = sorted(df[col_nivel_costo].dropna().astype(str).unique())
    nivel_sel = st.sidebar.multiselect("Nivel de costo", niveles, default=niveles)
    if nivel_sel:
        df_filtrado = df_filtrado[df_filtrado[col_nivel_costo].astype(str).isin(nivel_sel)]

if col_online:
    online_vals = sorted(df[col_online].dropna().astype(str).unique())
    online_sel = st.sidebar.multiselect("Pedido online", online_vals, default=online_vals)
    if online_sel:
        df_filtrado = df_filtrado[df_filtrado[col_online].astype(str).isin(online_sel)]

if col_reserva:
    reserva_vals = sorted(df[col_reserva].dropna().astype(str).unique())
    reserva_sel = st.sidebar.multiselect("Reserva de mesa", reserva_vals, default=reserva_vals)
    if reserva_sel:
        df_filtrado = df_filtrado[df_filtrado[col_reserva].astype(str).isin(reserva_sel)]

# ============================================================
# KPIs
# ============================================================

st.subheader("Indicadores principales")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

total_restaurantes = len(df_filtrado)
rating_promedio = df_filtrado[col_rating].mean() if col_rating else 0
votos_totales = df_filtrado[col_votos].sum() if col_votos else 0
alto_pct = df_filtrado[col_alto].mean() * 100 if col_alto else 0

kpi1.metric("Restaurantes", f"{total_restaurantes:,}")
kpi2.metric("Rating promedio", f"{rating_promedio:.2f}")
kpi3.metric("Votos totales", f"{votos_totales:,.0f}")
kpi4.metric("% Alto desempeño", f"{alto_pct:.1f}%")

# ============================================================
# GRÁFICOS
# ============================================================

st.subheader("Visualizaciones principales")

col1, col2 = st.columns(2)

with col1:
    if col_rating:
        fig_rating = px.histogram(
            df_filtrado,
            x=col_rating,
            nbins=20,
            title="Distribución de ratings"
        )
        st.plotly_chart(fig_rating, use_container_width=True)

with col2:
    if col_votos and col_rating:
        fig_votos = px.scatter(
            df_filtrado,
            x=col_votos,
            y=col_rating,
            color=col_alto if col_alto else None,
            title="Relación entre votos y rating",
            hover_data=[col_restaurante] if col_restaurante else None
        )
        st.plotly_chart(fig_votos, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    if col_localidad:
        top_localidades = (
            df_filtrado[col_localidad]
            .value_counts()
            .head(10)
            .reset_index()
        )
        top_localidades.columns = [col_localidad, "Cantidad"]

        fig_localidades = px.bar(
            top_localidades,
            x=col_localidad,
            y="Cantidad",
            title="Top 10 localidades con más restaurantes"
        )
        st.plotly_chart(fig_localidades, use_container_width=True)

with col4:
    if col_nivel_costo and col_alto:
        alto_costo = (
            df_filtrado.groupby(col_nivel_costo)[col_alto]
            .mean()
            .reset_index()
        )
        alto_costo[col_alto] = alto_costo[col_alto] * 100

        fig_costo = px.bar(
            alto_costo,
            x=col_nivel_costo,
            y=col_alto,
            title="% Alto desempeño por nivel de costo",
            labels={col_alto: "% Alto desempeño"}
        )
        st.plotly_chart(fig_costo, use_container_width=True)

col5, col6 = st.columns(2)

with col5:
    if col_online and col_alto:
        alto_online = (
            df_filtrado.groupby(col_online)[col_alto]
            .mean()
            .reset_index()
        )
        alto_online[col_alto] = alto_online[col_alto] * 100

        fig_online = px.bar(
            alto_online,
            x=col_online,
            y=col_alto,
            title="% Alto desempeño según pedido online",
            labels={col_alto: "% Alto desempeño"}
        )
        st.plotly_chart(fig_online, use_container_width=True)

with col6:
    if col_reserva and col_alto:
        alto_reserva = (
            df_filtrado.groupby(col_reserva)[col_alto]
            .mean()
            .reset_index()
        )
        alto_reserva[col_alto] = alto_reserva[col_alto] * 100

        fig_reserva = px.bar(
            alto_reserva,
            x=col_reserva,
            y=col_alto,
            title="% Alto desempeño según reserva de mesa",
            labels={col_alto: "% Alto desempeño"}
        )
        st.plotly_chart(fig_reserva, use_container_width=True)

# ============================================================
# TABLA
# ============================================================

st.subheader("Restaurantes destacados")

if col_alto and col_rating and col_votos:
    columnas_tabla = [
        col_restaurante,
        col_ciudad,
        col_localidad,
        col_cocina,
        col_rating,
        col_votos,
        col_costo,
        col_nivel_costo,
        col_alto
    ]

    columnas_tabla = [
        col for col in columnas_tabla
        if col is not None and col in df_filtrado.columns
    ]

    destacados = (
        df_filtrado[df_filtrado[col_alto] == 1]
        .sort_values(by=[col_rating, col_votos], ascending=False)
    )

    st.dataframe(destacados[columnas_tabla].head(20), use_container_width=True)

# ============================================================
# INSIGHTS
# ============================================================

st.subheader("Lectura ejecutiva")

st.markdown("""
- El dashboard permite identificar qué segmentos concentran restaurantes de mejor desempeño.
- La variable de alto desempeño combina rating y votos, por lo que considera calidad percibida y popularidad.
- Los filtros permiten comparar comportamiento por ciudad, nivel de costo, pedido online y reserva de mesa.
- Esta herramienta puede apoyar decisiones de posicionamiento, precios, servicios digitales y selección de ubicaciones.
""")
