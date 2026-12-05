# Análisis Exploratorio de la Calidad del Aire en Colombia (IDEAM)

## Descripción del Proyecto
Este proyecto presenta un dashboard interactivo desarrollado en Python y Streamlit para comunicar los resultados del Análisis Exploratorio de Datos (EDA) sobre las mediciones de calidad del aire en Colombia, utilizando datos abiertos otorgados por el Instituto de Hidrología, Meteorología y Estudios Ambientales (IDEAM).

El objetivo es transformar un análisis técnico en una herramienta visual e intuitiva orientada a tomadores de decisiones y a público no especializado, permitiendo filtrar dinámicamente por tipo de contaminante y rango de concentración para identificar patrones y episodios críticos.

## Enlace al Dashboard Publicado
🔗 [Ver Dashboard Interactivo en Streamlit Cloud](PENDIENTE_URL_STREAMLIT)

## Captura de Pantalla
![Captura del Dashboard](captura_dashboard.png)

## Hallazgos Principales del EDA
* **Predominio del material particulado:** El parámetro **PM10** es el contaminante monitoreado con mayor frecuencia, concentrando Bogotá D.C. cerca de un tercio de todos los registros evaluados.
* **Episodios extremos puntuales:** Aunque la mayoría de las mediciones se ubican en rangos bajos, se detectaron 156 valores atípicos con concentraciones elevadas que disparan la dispersión estadística.
* **Diferencias significativas entre partículas:** La validación estadística confirmó que las concentraciones promedio de **PM10** y **PM2.5** difieren de manera real y consistente, así como su distribución según el tipo de estación (fija o indicativa).
* **Evolución temporal:** Entre 2011 y 2018 se evidenció una disminución gradual en las concentraciones promedio registrados en las estaciones de monitoreo.

## Instalación y Ejecución Local
1. Clonar este repositorio:
   ```bash
   git clone https://github.com
   cd dashboard-calidad-aire
