# Trabajo Final – Lenguajes 2025

## 1. Información general

Materia: Lenguajes 2025  
Docentes: Juan Ignacio Torres – Lourdes Valli  
Fecha de entrega: Diciembre 2025  

Integrantes:
- Valentino Bustamante  
- Felipe Cazón  
- Ezequiel Melia  

Video presentación: https://www.youtube.com/watch?v=ckhY8VO1kN0
---

## 2. Descripción del proyecto

El presente trabajo corresponde al Trabajo Final de la materia Lenguajes 2025 y tiene como objetivo realizar un análisis exploratorio sobre un conjunto de datos de películas, aplicando conceptos de procesamiento de datos, visualización y modelado de relaciones.

El desarrollo del proyecto se apoya principalmente en un notebook de Python, donde se lleva a cabo la limpieza, exploración y análisis de los datos. Como complemento, se implementa una mini API REST que permite exponer parte de los resultados obtenidos.

---

## 3. Objetivos

- Analizar información relevante del dataset de películas (géneros, países, actores, presupuestos e ingresos).
- Obtener métricas y conclusiones a partir de los datos.
- Visualizar los resultados mediante gráficos.
- Modelar relaciones entre actores que aparecen juntos utilizando grafos.
- Exponer resultados del análisis a través de una mini API.

---

## 4. Herramientas y tecnologías utilizadas

- Python  
- Pandas y NumPy  
- Matplotlib y Seaborn  
- NetworkX  
- FastAPI  
- Jupyter Notebook  

---

## 5. Relación entre el notebook y la mini API

El proyecto se encuentra dividido en dos componentes principales:

- Notebook de análisis: contiene todo el proceso de carga, limpieza, exploración y análisis de los datos, así como la generación de métricas y visualizaciones.
- Mini API: permite acceder de forma estructurada a ciertos resultados del análisis sin necesidad de ejecutar el notebook completo.

De esta manera, el notebook se encarga del análisis y la API actúa como una capa de acceso a la información procesada, manteniendo una separación clara de responsabilidades.

---

## 6. Instrucciones de ejecución (local)

Se asume que los archivos del proyecto (notebook y código de la mini API) ya se encuentran descargados de forma local.

### 6.1 Requisitos previos
- Tener instalado Python 3.12.X
- Tener acceso a una terminal o consola

### 6.2 Instalación de dependencias
```bash
pip install -r requirements.txt
```

### 6.3 Ejecución del notebook
```bash
jupyter notebook
```
Abrir el notebook del proyecto y ejecutar las celdas en orden.
Recomendamos VS Code.

### 6.4 Ejecución de la mini API
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 5000
```

---

## 7. Ejecución del proyecto en Google Colab (recomendado)

Como alternativa a la ejecución local, el notebook puede ejecutarse en Google Colab, sin necesidad de instalar Python ni dependencias en la computadora.

### 7.1 Subir el notebook a Google Colab

1. Ingresar a https://colab.research.google.com  
2. Seleccionar la opción “Subir”  
3. Cargar el archivo `.ipynb` correspondiente al proyecto  

### 7.2 Carga de archivos de datos

Si el proyecto utiliza archivos externos (por ejemplo archivos CSV), se deben subir manualmente al entorno de Colab.

Verificar que los nombres de los archivos coincidan con los utilizados en el notebook.

### 7.3 Ejecución del análisis

Ejecutar las celdas del notebook en orden, desde la carga de datos hasta las visualizaciones y análisis finales.

### 7.4 Consideraciones sobre la mini API

La mini API desarrollada con FastAPI está pensada para ejecutarse de forma local.  
Google Colab no es el entorno recomendado para correr servidores web persistentes, por lo que la API debe ejecutarse siguiendo las instrucciones del punto 6.4.

