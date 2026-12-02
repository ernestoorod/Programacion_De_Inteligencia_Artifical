# Tienes un dataset de 24 observaciones almacenado en un array 1D con los números del 1 al 24.

# Realiza las siguientes operaciones de manipulación:

# Reorganiza el array en forma de (4, 6) y luego en (2, 3, 4).
# Aplana la matriz 2D usando .flatten() (copia) y .ravel() (vista). Modifica un elemento en cada uno 
# Crea dos matrices de (3, 3) con valores del 1 al 9 y del 10 al 18. Concaténalas verticalmente y horizontalmente.
# Divide un array de 20 elementos en 4 partes iguales y luego en 3 partes desiguales.
# Añade un eje de dimensión 1 a un vector de 5 elementos y luego elimínalo.

import numpy as np

arr_1 = np.arange(1, 25)

# Reorganiza el array en forma de (4, 6) y luego en (2, 3, 4).

# Cambiar forma
array_2d = arr_1.reshape(4, 6)
print("\nArray 2D reshape(4,6):\n", array_2d)

array_3d = arr_1.reshape(2, 3, 4)
print("\nArray 3D reshape(2,3,4):\n", array_3d)

# Aplana la matriz 2D usando .flatten() (copia) y .ravel() (vista). Modifica un elemento en cada uno y demuestra que solo .flatten() no afecta al original.

# Aplanar
array_flattened = arr_1.flatten()
array_flattened[8] = 111
print("\nArray aplanado:", array_flattened)

# Flatten vs Ravel (ravel devuelve vista cuando es posible)
array_raveled = arr_1.ravel()
array_raveled[3] = 999
print("Array con ravel:", array_raveled)

# Original
print("Array original:", arr_1)

# Crea dos matrices de (3, 3) con valores del 1 al 9 y del 10 al 18. Concaténalas verticalmente y horizontalmente.

matriz_a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])  # np.arange(1, 10).reshape(3, 3)
matriz_b = np.array([[10, 11, 12], [13, 14, 15], [16, 17, 18]]) # np.arange(10, 19).reshape(3, 3)

print("Array a:\n", matriz_a)
print("\nArray b:\n", matriz_b)

# Concatenar verticalmente (añadir filas)
vertical = np.stack([matriz_a, matriz_b], axis=0)
print("\nConcatenación vertical (axis=0):\n", vertical)

# Concatenar horizontalmente (añadir columnas)
horizontal = np.stack([matriz_a, matriz_b], axis=1)
print("\nConcatenación horizontal (axis=1):\n", horizontal)

# Divide un array de 20 elementos en 4 partes iguales y luego en 3 partes desiguales.

arr_2 = np.arange(20)
partes = np.split(arr_2, 4)
print("Dividido en 4 partes iguales:")
for i, p in enumerate(partes):
    print(f"  Parte {i}:", p)

print("Dividido en 3 partes desiguales:")
partes3 = np.array_split(arr_2, 3)
for i, p in enumerate(partes3):
    print(f"  Parte {i}:", p)

# Añade un eje de dimensión 1 a un vector de 5 elementos y luego elimínalo.
vector = np.arange(5)
print("\nVector original:", vector, "- forma:", vector.shape)
v_expandido = np.expand_dims(vector, axis=0)  # añadir eje en posición 1 en el axis
print("Expandido (1, 3):", "\n" , v_expandido, "- forma:", v_expandido.shape)
v_reducido = v_expandido.squeeze()  # eliminar ejes de dimensión 1
print("Reducido:", v_reducido, "- forma:", v_reducido.shape)