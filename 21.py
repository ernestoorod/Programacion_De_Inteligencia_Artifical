import pandas as pd

# Dataset de características
datos_caracteristicas = pd.DataFrame({
    "car_a": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0],
    "car_b": [2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0],
    "car_c": [10.0, 8.0, 6.0, 4.0, 2.0, 1.0, 3.0, 5.0, 7.0, 9.0],
    "objetivo": [3.0, 5.0, 8.0, 10.0, 12.0, 14.0, 16.0, 18.0, 20.0, 22.0]
})

# Tareas:

# 1. Calcula la matriz de correlación de todas las columnas.
matriz_correlacion = datos_caracteristicas.corr()
print(matriz_correlacion)

# 2. Identifica qué característica tiene la correlación más alta con el objetivo.
corr_objetivo = matriz_correlacion["objetivo"].drop("objetivo")
mejor = corr_objetivo.abs().idxmax()
print("La más correlacionada con el objetivo es:", mejor)

# 3. Si car_a y car_b están muy correlacionadas (> 0.95), considera eliminar una.
correlacion_ab = matriz_correlacion.loc["car_a", "car_b"]
print("Correlacion entre car_a y car_b: ", correlacion_ab)

if correlacion_ab > 0.95:
    datos_caracteristicas = datos_caracteristicas.drop(columns=["car_b"])
    print("Se ha borrado la columna car_b")
    print(datos_caracteristicas.columns)

# ¿Por qué podría ser importante esto para un modelo de IA?

# car_a y car_b tienen correlación 1.0 (car_b = car_a * 2), así que aportan la misma información.

# Mantener las dos no es necesario: no ayuda al modelo, lo hace más lento y en modelos como
# la regresión lineal provoca multicolinealidad (coeficientes inestables y difíciles de interpretar).

# Eliminar una simplifica el modelo y reduce el riesgo de sobreajuste.


