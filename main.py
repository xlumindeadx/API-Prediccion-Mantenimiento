
import pandas as pd
import joblib
from fastapi import FastAPI
from pydantic import BaseModel

# CREAR LA API
app = FastAPI(
    title="API de Prediccion de Mantenimiento",
    description="Prediccion del costo de mantenimiento segun los kilometros recorridos",
    version="1.0"
)

# CARGAR EL MODELO ENTRENADO
modelo = joblib.load("modelo_mantenimiento.pkl")

# DEFINIR LOS DATOS DE ENTRADA
class DatosEntrada(BaseModel):
    kilometros_recorridos: float

# 1. RUTA DE INICIO
@app.get("/")
def inicio():
    return {
        "mensaje": "API de prediccion de mantenimiento funcionando"
    }

#  RUTA DE PREDICCION
@app.post("/predecir")
def predecir(datos: DatosEntrada):
    entrada = pd.DataFrame({"Kilometros_recorridos": [datos.kilometros_recorridos]})
    prediccion = modelo.predict(entrada)[0]

    # MOSTRAR LOS RESULTADOS
    return {
        "kilometros_recorridos": datos.kilometros_recorridos,
        "costo_estimado": round(float(prediccion), 2)
    }


