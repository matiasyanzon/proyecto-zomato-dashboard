
# Dashboard Analítico de Restaurantes - Zomato

## Descripción del proyecto

Este proyecto corresponde a una solución analítica end-to-end desarrollada a partir de datos de restaurantes registrados en Zomato. El objetivo es analizar el desempeño de los restaurantes considerando variables como rating, votos, costo promedio, ciudad, tipo de cocina, pedido online y reserva de mesa.

La solución incluye limpieza de datos, análisis exploratorio, creación de variables derivadas, modelamiento predictivo básico y un dashboard interactivo desarrollado con Streamlit y Plotly.

## Problema de negocio

Los restaurantes presentes en plataformas digitales compiten en un entorno altamente dinámico, donde la valoración de los usuarios, la popularidad, el precio y los servicios disponibles pueden influir en su desempeño comercial.

Sin una herramienta analítica, resulta difícil identificar qué características están asociadas a mejores resultados. Por eso, este proyecto busca entregar una solución visual e interactiva que apoye la toma de decisiones estratégicas.

## Objetivo general

Construir una solución analítica interactiva que permita explorar, comparar y evaluar el desempeño de restaurantes en Zomato, aplicando limpieza de datos, análisis exploratorio, visualización interactiva y modelamiento predictivo básico.

## Objetivos específicos

- Limpiar y transformar el dataset original.
- Identificar patrones relevantes según rating, votos, costo, ciudad y servicios disponibles.
- Crear variables derivadas como nivel de costo y alto desempeño.
- Desarrollar un modelo básico para clasificar restaurantes de alto desempeño.
- Construir un dashboard interactivo para apoyar la toma de decisiones.

## Dataset

El dataset utilizado contiene información de restaurantes registrados en Zomato, incluyendo variables como:

- Nombre del restaurante
- Ciudad
- Localidad
- Tipo de cocina
- Rating promedio
- Cantidad de votos
- Costo promedio para dos personas
- Disponibilidad de pedido online
- Reserva de mesa

## Variable de alto desempeño

Se creó la variable `alto_desempeno`, que identifica restaurantes con buen rendimiento considerando dos criterios:

- Rating igual o superior a 4.0.
- Cantidad de votos igual o superior a la mediana del dataset.

Esta definición permite combinar calidad percibida y popularidad.

## Herramientas utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly

## Estructura del repositorio

```text
proyecto-zomato/
│
├── app.py
├── requirements.txt
├── README.md
├── zomato_limpio_final.csv
└── Untitled0.ipynb
## Estado del proyecto

Proyecto desarrollado con notebook analítico, dashboard interactivo, documentación y dataset procesado.
