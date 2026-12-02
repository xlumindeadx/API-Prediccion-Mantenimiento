# API de Predicción del Costo de Mantenimiento de Vehículos

## Descripción del proyecto

Este proyecto utiliza Machine Learning para predecir el costo de mantenimiento de un vehículo según los kilómetros recorridos.

Se implementa un modelo de **Regresión Lineal** utilizando Python y la biblioteca Scikit-learn. Además, se desarrolla una API con FastAPI para realizar predicciones de manera sencilla.

## Objetivo

Desarrollar un modelo de aprendizaje automático que permita estimar el costo de mantenimiento de un vehículo a partir de sus kilómetros recorridos.

## Tecnologías utilizadas

- Python
- Pandas
- Matplotlib
- Scikit-learn
- Joblib
- FastAPI
- Uvicorn
- Render
- GitHub

## Estructura del proyecto

```text
ML_Diego/
│
├── entrenar.py
├── main.py
├── modelo_mantenimiento.pkl
├── requirements.txt
├── .gitignore
└── README.md
```

## Funcionamiento del modelo

El modelo utiliza los siguientes datos:

| Kilómetros recorridos | Costo de mantenimiento |
|---:|---:|
| 10 | 150 |
| 20 | 190 |
| 30 | 220 |
| 40 | 270 |
| 50 | 300 |
| 60 | 340 |
| 70 | 380 |
| 80 | 420 |

Se utiliza la variable `Kilometros_recorridos` como entrada (X) y `Costo_Mantenimiento` como variable de salida (Y).

## Evaluación del modelo

Para evaluar el rendimiento del modelo se utilizan las siguientes métricas:

- **R²:** coeficiente de determinación.
- **MAE:** error absoluto medio.

También se genera una gráfica que representa los datos reales y la línea de regresión.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DE_TU_REPOSITORIO
```

### 2. Ingresar a la carpeta

```bash
cd ML_Diego
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual en Windows

```powershell
venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Entrenar el modelo

```bash
python entrenar.py
```

Este proceso genera el archivo `modelo_mantenimiento.pkl`, que contiene el modelo entrenado.

### 7. Ejecutar la API

```bash
python -m uvicorn main:app --reload
```

## Uso de la API

La API permite realizar predicciones mediante una solicitud POST.

### Endpoint de predicción

```text
POST /predecir
```

### Ejemplo de entrada

```json
{
  "kilometros_recorridos": 90
}
```

### Ejemplo de respuesta

```json
{
  "kilometros_recorridos": 90,
  "costo_estimado": 458.21
}
```

*Nota: el costo estimado exacto depende de los parámetros obtenidos durante el entrenamiento del modelo.*

## Documentación interactiva

FastAPI permite probar los endpoints desde Swagger UI:

```text
/docs
```

## Despliegue

La API se encuentra desplegada utilizando **Render**, lo que permite acceder al servicio desde internet.

- **Enlace de la API:** PENDIENTE DE AGREGAR
- **Documentación de la API:** PENDIENTE DE AGREGAR

## Autor

Proyecto académico de Machine Learning.

Desarrollado con Python y herramientas de aprendizaje automático.

## Conclusión

Este proyecto permite aplicar los conceptos de regresión lineal para resolver un problema de predicción relacionado con el mantenimiento de vehículos. Además, demuestra cómo integrar un modelo de Machine Learning con una API desarrollada en FastAPI y desplegarla en la nube mediante Render.
