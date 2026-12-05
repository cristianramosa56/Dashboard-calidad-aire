# Dashboard Interactivo: Análisis Exploratorio de la Calidad del Aire en Colombia (IDEAM)

## Descripción del Proyecto

Este proyecto consiste en el diseño, desarrollo y despliegue en la nube de un **dashboard analítico interactivo** construido con **Python** y **Streamlit**, cuyo propósito es comunicar de forma clara, visual y accesible los hallazgos del **Análisis Exploratorio de Datos (EDA)** realizados sobre el monitoreo de la calidad del aire y variables meteorológicas en Colombia.

La fuente de información corresponde a los registros oficiales del **Instituto de Hidrología, Meteorología y Estudios Ambientales (IDEAM)**, disponibles a través del portal de Datos Abiertos del Gobierno de Colombia (`datos.gov.co`). El dataset evaluado abarca **1,000 registros** recolectados en **154 estaciones de monitoreo** distribuidas a lo largo de **17 departamentos** del territorio nacional, cubriendo mediciones históricas entre los años **2011 y 2018**.

El objetivo de esta aplicación es mostrar el análisis estadístico en una herramienta de visualización que otorga el apoyo a la toma de decisiones para los gestores ambientales, las autoridades locales y el público no especializado, permitiendo explorar dinámicamente los contaminantes monitoreados, detectar episodios críticos de contaminación y comprender el comportamiento de las distintas estaciones sin necesidad de interpretar código ni funciones estadísticas complejas.

## Enlaces del Proyecto

* **Aplicación Web en Vivo (Streamlit Community Cloud):** 🔗 [Acceder al Dashboard Interactivo](https://dashboard-calidad-aire-igddma3gjwzrvxbtqrrndy.streamlit.app/)
* **Fuente Original de Datos (Datos Abiertos Colombia):** 🔗 [Calidad del Aire en Colombia - IDEAM](https://www.datos.gov.co/resource/kekd-7v7h.csv)

## Vista Previa de la Aplicación

![Primera captura del Dashboard Interactivo](Captura_dasboard1.png)
![Segunda captura del Dashboard Interactivo](Captura_dasboard2.png)
![Tercera captura del Dashboard Interactivo](Captura_dasboard3.png)

## Funcionalidades y Arquitectura del Dashboard

La interfaz está organizada en un panel lateral de control y cuatro secciones analíticas principales:

1. **Barra Lateral de Filtros Dinámicos (`Sidebar`):**
   * **Filtro Categórico (`selectbox`):** Permite seleccionar un contaminante o variable meteorológica específica (como `PM10`, `PM2.5`, `O3`, `NO2`, `SO2`, temperatura, viento, entre otros) o visualizar el consolidado general.
   * **Filtro Numérico (`slider`):** Permite acotar el rango de concentración promedio medida para aislar condiciones normales frente a episodios extremos.
2. **Sección 1 — Exploración de Datos:**
   * Tarjetas de métricas dinámicas (`st.metric`) que actualizan en tiempo real el **conteo de registros filtrados**, la **media (concentración promedio)** y la **desviación estándar**.
   * Tabla interactiva (`st.dataframe`) para inspeccionar los registros detallados por estación, municipio, año y tipo de monitoreo.
3. **Sección 2 — Visualizaciones Principales:**
   * **Frecuencia de mediciones por tipo de contaminante:** Gráfico de barras que evidencia qué parámetros tienen mayor cobertura de vigilancia en el país.
   * **Distribución de concentraciones y valores extremos:** Diagrama de caja (*boxplot*) que facilita la detección visual de valores atípicos (*outliers*) y la dispersión de los datos.
   * **Relación entre concentración promedio y valor típico (Mediana):** Gráfico de dispersión segmentado por **tipo de estación** (fija vs. indicativa), permitiendo identificar qué tipo de infraestructura captura los picos más altos.
4. **Sección 3 — Validación Estadística:**
   * Síntesis en lenguaje cotidiano de las pruebas de hipótesis aplicadas previamente en el EDA (comparación de grupos entre material particulado grueso y fino, y asociación entre contaminante y tipo de estación).
5. **Sección 4 — Hallazgos y Recomendaciones:**
   * Narrativa estructurada en cuatro bloques (*¿Qué analicé?*, *¿Qué encontré?*, *¿Qué significa?* y *¿Qué se recomendaría?*) orientada a la acción institucional y ambiental.

## Hallazgos Clave del Análisis (EDA)

* **Predominio del material particulado y centralización urbana:** El material particulado respirable (**PM10**) es el parámetro más vigilado en Colombia. Asimismo, cerca de una tercera parte de todos los reportes del conjunto de datos se concentran en **Bogotá D.C.**, operados mayoritariamente mediante estaciones fijas.
* **Episodios extremos focalizados:** Aunque la gran mayoría de las mediciones se mantienen en niveles bajos y estables, se identificaron **156 registros atípicos** con concentraciones extraordinariamente elevadas. Estos episodios puntuales elevan la media general (115.07) muy por encima de la mediana, demostrando la importancia de analizar los picos críticos de forma independiente.
* **Diferencias reales entre PM10 y PM2.5:** La validación estadística confirmó que las concentraciones promedio de partículas gruesas (**PM10**) y partículas finas (**PM2.5**) presentan diferencias consistentes que no responden al azar, además de existir una relación directa entre el contaminante medido y el tipo de estación empleada.
* **Tendencia histórica favorable:** Al observar la serie temporal comprendida entre **2011 y 2018**, se evidencia una reducción gradual en los niveles promedio registrados por las estaciones de monitoreo evaluadas.

## Estructura del Repositorio

```text
dashboard-calidad-aire/
├── app.py                   # Código fuente principal de la aplicación en Streamlit
├── calidad_aire.csv         # Conjunto de datos depurado del IDEAM (1,000 registros)
├── requirements.txt         # Dependencias de Python necesarias para el despliegue
├── captura_dashboard.png    # Evidencia visual de la aplicación desplegada
└── README.md                # Documentación completa del proyecto
```


## Guía de Instalación y Ejecución Local

Si deseas ejecutar este proyecto en tu propio equipo, sigue estos pasos:

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com
   cd dashboard-calidad-aire
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/Mac:
   source venv/bin/activate
   ```

3. **Instalar las librerías requeridas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicación con Streamlit:**
   ```bash
   streamlit run app.py
   ```
   La aplicación se abrirá automáticamente en tu navegador en la dirección `http://localhost:8501`.

## Información Académica

* **Autor:** Cristian Johan Alonso Ramos
* **Programa:** Especialización en Ciencia y Análisis de Datos
* **Curso:** Programación para el Análisis de Datos (Código: `203008069`) — Grupo 48
* **Institución:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** Diciembre de 2026
