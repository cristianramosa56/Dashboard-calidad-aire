import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración general de la página
st.set_page_config(
    page_title="Dashboard Calidad del Aire - Colombia",
    page_icon="🌿",
    layout="wide"
)

# Título descriptivo del análisis y del dataset
st.title("Análisis de la Calidad del Aire en Colombia (IDEAM)")
st.markdown(
    "Panel interactivo para la exploración de mediciones atmosféricas, detección de episodios críticos "
    "y apoyo en la toma de decisiones para la gestión ambiental."
)

# Carga y limpieza de datos con caché
@st.cache_data
def cargar_datos():
    url = "https://www.datos.gov.co/resource/kekd-7v7h.csv"
    df = pd.read_csv(url)
    
    nombres_variables = {
        "id_estacion": "Id_estacion",
        "autoridad_ambiental": "Autoridad_ambiental",
        "estaci_n": "Estacion",
        "latitud": "Latitud",
        "longitud": "Longitud",
        "variable": "Variable",
        "unidades": "Unidades",
        "tiempo_de_exposici_n_horas": "Tiempo_exposicion",
        "a_o": "Año",
        "promedio": "Promedio",
        "suma": "Suma",
        "no_de_datos": "Numero_datos",
        "representatividad_temporal": "Representatividad_temporal",
        "excedencias_limite_actual": "Excedencias_limite_actual",
        "porcentaje_excedencias_limite": "Porcentaje_excedencias_limite",
        "mediana": "Mediana",
        "percentil_98": "Percentil_98",
        "m_ximo": "Maximo",
        "fechas_horas_del_m_ximo": "Fecha_hora_maximo",
        "m_nimo": "Minimo",
        "fechas_horas_del_m_nimo": "Fecha_hora_minimo",
        "d_as_de_excedencias": "Dias_excedencias",
        "c_digo_del_departamento": "Codigo_departamento",
        "nombre_del_departamento": "Nombre_departamento",
        "c_digo_del_municipio": "Codigo_municipio",
        "nombre_del_municipio": "Nombre_municipio",
        "tipo_de_estaci_n": "Tipo_estacion",
        "ubicacion": "Ubicacion",
    }
    df.rename(columns=nombres_variables, inplace=True)
    return df

calidad_aire = cargar_datos()

# ==============================================================================
# SIDEBAR CON FILTROS INTERACTIVOS (1 Categórica + 1 Numérica)
# ==============================================================================
with st.sidebar:
    st.header("Filtros de Exploración")
    st.markdown("Ajusta los criterios para actualizar dinámicamente los datos y gráficos:")
    
    # 1. Filtro de variable categórica (selectbox)
    lista_contaminantes = ["Todos"] + sorted(calidad_aire["Variable"].dropna().unique().tolist())
    contaminante_sel = st.selectbox(
        "Tipo de contaminante / parámetro:",
        options=lista_contaminantes,
        index=0
    )
    
    # 2. Filtro de variable numérica (slider)
    min_prom = float(calidad_aire["Promedio"].min())
    max_prom = float(calidad_aire["Promedio"].max())
    rango_promedio = st.slider(
        "Rango de concentración promedio medida:",
        min_value=min_prom,
        max_value=max_prom,
        value=(min_prom, max_prom)
    )

# Aplicar filtros dinámicos
df_filtrado = calidad_aire[
    (calidad_aire["Promedio"] >= rango_promedio[0]) &
    (calidad_aire["Promedio"] <= rango_promedio[1])
]

if contaminante_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Variable"] == contaminante_sel]

# ==============================================================================
# SECCIÓN 1: EXPLORACIÓN DE DATOS
# ==============================================================================
st.header("1. Exploración de Datos")

col1, col2, col3 = st.columns(3)
col1.metric("Conteo de Registros", f"{len(df_filtrado):,}")

if len(df_filtrado) > 0:
    media_val = df_filtrado["Promedio"].mean()
    std_val = df_filtrado["Promedio"].std()
    col2.metric("Media (Concentración Promedio)", f"{media_val:,.2f}")
    col3.metric("Desviación Estándar", f"{std_val:,.2f}" if pd.notna(std_val) else "0.00")
else:
    col2.metric("Media (Concentración Promedio)", "N/A")
    col3.metric("Desviación Estándar", "N/A")

st.dataframe(df_filtrado, use_container_width=True, height=300)

# ==============================================================================
# SECCIÓN 2: VISUALIZACIONES (3 gráficos de Tarea 3 Parte 3)
# ==============================================================================
st.header("2. Visualizaciones Principales")

if len(df_filtrado) == 0:
    st.warning("No hay registros que coincidan con los filtros seleccionados. Amplía el rango en el panel izquierdo.")
else:
    g1, g2 = st.columns(2)

    # Gráfico 1: Frecuencia de contaminantes (Diagrama de barras)
    with g1:
        st.subheader("Frecuencia de mediciones por tipo de contaminante")
        fig1, ax1 = plt.subplots(figsize=(8, 5))
        orden_var = df_filtrado["Variable"].value_counts().index
        sns.countplot(data=df_filtrado, x="Variable", order=orden_var, palette="viridis", ax=ax1)
        ax1.set_xlabel("Contaminante o parámetro monitoreado")
        ax1.set_ylabel("Cantidad de registros")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()
        st.pyplot(fig1)

    # Gráfico 2: Distribución y detección de valores atípicos (Boxplot)
    with g2:
        st.subheader("Distribución de concentraciones y valores extremos")
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        sns.boxplot(x=df_filtrado["Promedio"], color="skyblue", ax=ax2)
        ax2.set_xlabel("Valor promedio registrado")
        plt.tight_layout()
        st.pyplot(fig2)

    # Gráfico 3: Relación entre Promedio y Mediana (Scatter plot)
    st.subheader("Relación entre el nivel promedio y el valor típico (Mediana)")
    fig3, ax3 = plt.subplots(figsize=(10, 4))
    sns.scatterplot(
        data=df_filtrado,
        x="Promedio",
        y="Mediana",
        hue="Tipo_estacion",
        palette="Set1",
        ax=ax3
    )
    ax3.set_xlabel("Concentración promedio")
    ax3.set_ylabel("Valor mediano (centro de los datos)")
    ax3.legend(title="Tipo de estación")
    plt.tight_layout()
    st.pyplot(fig3)

# ==============================================================================
# SECCIÓN 3: VALIDACIÓN ESTADÍSTICA (Resultado de Tarea 3 Parte 1)
# ==============================================================================
st.header("3. Validación Estadística")

st.info(
    "**Comparación entre material particulado grueso (PM10) y fino (PM2.5):**\n\n"
    "Al evaluar las mediciones históricas de ambos contaminantes en las estaciones de monitoreo del país, "
    "confirmamos mediante una prueba formal de comparación de grupos que **las concentraciones promedio de PM10 y PM2.5 "
    "presentan diferencias reales y consistentes**, las cuales no se deben a variaciones casuales de las mediciones. "
    "Adicionalmente, comprobamos que el tipo de contaminante registrado está estrechamente ligado al tipo de estación "
    "(fija o indicativa) utilizada para el monitoreo."
)

# ==============================================================================
# SECCIÓN 4: HALLAZGOS Y RECOMENDACIONES (Narrativa para audiencia no técnica)
# ==============================================================================
st.header("4. Hallazgos y Recomendaciones para la Toma de Decisiones")

st.markdown("""
### ¿Qué analicé?
Se evaluaron 1,000 registros históricos de monitoreo de calidad del aire y variables meteorológicas recolectados por el Instituto de Hidrología, Meteorología y Estudios Ambientales (IDEAM) en 154 estaciones distribuidas en 17 departamentos de Colombia. El propósito del estudio fue identificar qué contaminantes se vigilan con mayor frecuencia, detectar episodios donde la contaminación supera los niveles habituales y comparar el comportamiento de las mediciones según el tipo de estación.

### ¿Qué encontré?
1. **Concentración del monitoreo:** El material particulado (especialmente PM10) es el contaminante más vigilado en el país, y cerca de una tercera parte de todos los reportes provienen de Bogotá D.C., principalmente a través de estaciones fijas.
2. **Episodios extremos aislados:** Aunque la mayoría de las mediciones se mantienen en rangos bajos y estables, existen 156 registros con concentraciones extraordinariamente altas que disparan los promedios generales y generan alertas ambientales puntuales.
3. **Evolución en el tiempo:** Entre 2011 y 2018 se observa una disminución gradual en los niveles promedio registrados en las estaciones evaluadas.

### ¿Qué significa?
Para la gestión ambiental y la salud pública, estos resultados demuestran que los picos críticos de contaminación no ocurren de manera uniforme en todo el territorio, sino que responden a episodios focalizados (como congestión vehicular, actividad industrial o condiciones climáticas adversas). Asimismo, depender únicamente de promedios generales puede ocultar alertas locales graves si no se observan los casos extremos por separado.

### ¿Qué se recomendaría?
* **Priorizar zonas críticas:** Focalizar las acciones de control vehicular e industrial en las estaciones que concentran los picos extremos y los días con mayor número de alertas, especialmente en centros urbanos densos como Bogotá.
* **Ampliar la cobertura territorial:** Fortalecer la red de monitoreo en departamentos con menor presencia de estaciones para evitar que el diagnóstico nacional dependa excesivamente de unas pocas ciudades.
* **Monitoreo preventivo por tipo de partícula:** Mantener estrategias diferenciadas de seguimiento para partículas gruesas (PM10) y finas (PM2.5), dado que presentan dinámicas distintas y requieren medidas específicas de mitigación.
""")
