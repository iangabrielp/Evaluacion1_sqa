import random
import time   


def seleccion(arr):
    for i in range(len(arr)):
        indice_minimo = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[indice_minimo]:
                indice_minimo = j
        arr[i], arr[indice_minimo] = arr[indice_minimo], arr[i]
    return arr

def burbuja(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        izquierda = arr[:mid]
        derecha = arr[mid:]

        merge_sort(izquierda)
        merge_sort(derecha)

        i = j = k = 0
        while i < len(izquierda) and j < len(derecha):
            if izquierda[i] < derecha[j]:
                arr[k] = izquierda[i]
                i += 1
            else:
                arr[k] = derecha[j]
                j += 1
            k += 1

        while i < len(izquierda):
            arr[k] = izquierda[i]
            i += 1
            k += 1

        while j < len(derecha):
            arr[k] = derecha[j]
            j += 1
            k += 1
    return arr


lista = [random.randint(1, 100000) for _ in range(20000)]


lista_seleccion = lista.copy()
lista_burbuja = lista.copy()
lista_merge = lista.copy()


inicio = time.time()
seleccion(lista_seleccion)
tiempo_seleccion = time.time() - inicio

inicio = time.time()
burbuja(lista_burbuja)
tiempo_burbuja = time.time() - inicio

inicio = time.time()
merge_sort(lista_merge)
tiempo_merge = time.time() - inicio


print("Resultados de tiempo de ejecución:")
print(f"Selección: {tiempo_seleccion:.4f} segundos")
print(f"Burbuja: {tiempo_burbuja:.4f} segundos")
print(f"MergeSort: {tiempo_merge:.4f} segundos")
