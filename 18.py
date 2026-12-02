# Tienes las notas de dos grupos de estudiantes en un examen:

# Grupo A: [7.5, 8.0, 6.5, 9.0, 7.0]
# Grupo B: [8.5, 7.0, 7.5, 8.0, 6.5]
# Realiza las siguientes operaciones:

# Calcula la suma, resta, multiplicación y división elemento a elemento de ambos grupos.
# Calcula la media, mediana, desviación estándar y varianza de cada grupo.
# Calcula el producto matricial de la transpuesta del Grupo A por el Grupo B (como vectores fila × vector columna).
# Crea un array con los ángulos [0, π/6, π/4, π/3, π/2] radianes y calcula seno, coseno y tangente de cada uno.
# Calcula las estadísticas ignorando NaN de un array que contiene [5.0, np.nan, 7.0, np.nan, 9.0].

import numpy as np

grupo_a = np.array([7.5, 8.0, 6.5, 9.0, 7.0])
grupo_b = np.array([8.5, 7.0, 7.5, 8.0, 6.5])

# Calcula la suma, resta, multiplicación y división elemento a elemento de ambos grupos.

print("\nSuma:", grupo_a + grupo_b)
print("Resta:", grupo_a - grupo_b)
print("Multiplicación elemento a elemento:", grupo_a * grupo_b)
print("División:", grupo_a / grupo_b)

# Calcula la media, mediana, desviación estándar y varianza de cada grupo.

# Grupo A
print("\nMedia, mediana, desviación estándar y varianza del grupo A")
print("Media (promedio) grupo A:", np.mean(grupo_a))
print("Mediana grupo A:", np.median(grupo_a))
print("Desviación estándar grupo A:", np.std(grupo_a)) 
print("Varianza grupo A:", np.var(grupo_a))

# Grupo B
print("\nMedia, mediana, desviación estándar y varianza del grupo B")
print("Media (promedio) grupo B:", np.mean(grupo_b))
print("Mediana grupo B:", np.median(grupo_b))
print("Desviación estándar grupo B:", np.std(grupo_b)) 
print("Varianza grupo B:", np.var(grupo_b))

# Calcula el producto matricial de la transpuesta del Grupo A por el Grupo B (como vectores fila × vector columna).

print("\nProducto matricial de la transpuesta del Grupo A por el Grupo B:", grupo_a.T@grupo_b)

# Crea un array con los ángulos [0, π/6, π/4, π/3, π/2] radianes y calcula seno, coseno y tangente de cada uno.
angulos = np.array([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2])
print("\nSeno:", np.sin(angulos))
print("Coseno:", np.cos(angulos))
print("Tangente:", np.tan(angulos))

# Calcula las estadísticas ignorando NaN de un array que contiene [5.0, np.nan, 7.0, np.nan, 9.0].

array_c = np.array([5.0, np.nan, 7.0, np.nan, 9.0])

array_filtrado = array_c[array_c >= 0]

# np.nanYLOQUESEA(nansum, nanmean, nanmedian) para no contar el NaN o si no hacer el filtro de arriba
    
# Estadísticas globales
print("\nEstadísticas de array sin NaN:")
print("Suma:", np.sum(array_filtrado))
print("Media (promedio):", np.mean(array_filtrado))
print("Mediana:", np.median(array_filtrado))
print("Desviación estándar:", np.std(array_filtrado)) 
print("Varianza:", np.var(array_filtrado))
print("Mínimo:", np.min(array_filtrado))
print("Máximo:", np.max(array_filtrado))
print("Índice del mínimo:", np.argmin(array_filtrado))
print("Índice del máximo:", np.argmax(array_filtrado))

