# Se te da un array 1D con las temperaturas máximas diarias de una semana:
# `[18, 22, 19, 25, 21, 20, 23]`.

# Realiza las siguientes tareas de indexación y slicing:

# 1.  Extrae la temperatura del tercer día.
# 2.  Extrae las temperaturas del segundo al quinto día (inclusive).
# 3.  Invierte el array completo.
# 4.  Crea un array 2D de forma `(4, 3)` con los números del 1 al 12 
# y extrae la submatriz formada por las filas 0 y 2, y las columnas 1 y 2.
# 5.  Demuestra la diferencia entre `.copy()` y `.view()` 
# modificando la primera temperatura de la vista y de la copia.

import numpy as np

array_1d = np.array([18, 22, 19, 25, 21, 20, 23])

print("Extrae temperatura tercer dia:", array_1d[2])
print("Extrae las temperaturas del segundo dia al quinto:", array_1d[2:5])
print("Invierte el array completo:", array_1d[::-1])

array_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
# matriz = np.arange(1,13) // otra forma de hacer el array2
# matriz = matriz.reshape(4,3) // otra forma de hacer el array2, van las dos juntas
print("\nArray 2D:\n", array_2d)
print("Submatriz (filas 0-2, columnas 1-2):\n", array_2d[[0, 2], 1:3])

copia = array_1d.copy()  
vista = array_1d.view()

copia[0] =  99
vista[0] = -99

print("Copia: ", copia)
print("Vista: ", vista)
print("Original: ", array_1d)