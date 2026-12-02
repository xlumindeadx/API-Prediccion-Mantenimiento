
import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# Prediccion del costo de mantenimiento el ejercicio 2

Datos = {
    "Vehiculo": [1, 2, 3, 4, 5, 6, 7, 8],
    "Kilometros_recorridos": [10, 20, 30, 40, 50, 60, 70, 80],
    "Costo_Mantenimiento": [150, 190, 220, 270, 300, 340, 380, 420]
}

# Creo el DataFrame 
df = pd.DataFrame(Datos)
print(df)

# Identifico las variables
X = df[["Kilometros_recorridos"]]
Y = df["Costo_Mantenimiento"]

# Creo el modelo 
modelo = LinearRegression() 
modelo.fit(X, Y) # Entreno

#  los resultados/modelo
print("Pendiente:", modelo.coef_[0])
print("Intercepto:", modelo.intercept_)

# Asigno un nuevo valor
nuevo_dato = pd.DataFrame({
    "Kilometros_recorridos": [90]
})

# Realizo la prediccion
prediccion = modelo.predict(nuevo_dato)
print("Costo Estimado:", prediccion[0])
Y_predicho = modelo.predict(X)


r2 = r2_score(Y, Y_predicho)
mae = mean_absolute_error(Y, Y_predicho)

# MOSTRAR LOS RESULTADOS
print("\nEvaluacion del modelo")
print(f"R² (Coeficiente de determinacion): {r2:.4f}")
print(f"MAE (Error absoluto medio): {mae:.4f}")

# Guardo el modelo  entrenado para  la API
joblib.dump(modelo, "modelo_mantenimiento.pkl")
print("\nModelo guardado correctamente")

#  la grafdispersion
plt.scatter(
    X["Kilometros_recorridos"],
    Y,
    label="Costos de Mantenimiento"
)

# linea de regresion
plt.plot(
    X["Kilometros_recorridos"],
    Y_predicho,
    color="red",
    label="Linea de regresion"
)

# nombres ejes
plt.xlabel("Kilometros recorridos")
plt.ylabel("Costo de mantenimiento")
plt.title("Regresion lineal: Kilometros y costos")# titulo a la grafica
# leyenda y cuadricula
plt.legend()
plt.grid()
plt.show()
