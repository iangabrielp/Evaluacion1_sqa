
def mcd_recursivo(a,b):
    if b == 0:
        return a
    else:
        return mcd_recursivo(b, a % b)
    
def mcd_iterativo(a,b):
    while b != 0:
        a,b= b, a % b
        return a
    
def contar_elementos_recursivos(lista):
    total =0
    for elemento in lista:
        if isinstance(elemento, list):
            total += contar_elementos_recursivos(elemento)
        else:
            total +=1
    return total

def contar_elementos_iterativos(lista):
    total =0
    pila= lista.copy()
    while pila:
        elemento=pila.pop()
        if isinstance(elemento, list):
            pila.extend(elemento)
        else:
            total +=1
    return total


num1 = 48
num2 = 18
print("MCD recursivo:", mcd_recursivo(num1, num2))
print("MCD iterativo:", mcd_iterativo(num1, num2))


lista_anidada = [1, [2, 3], [4, [5, 6]], 7]
print("Conteo recursivo:", contar_elementos_recursivos(lista_anidada))
print("Conteo iterativo:", contar_elementos_iterativos(lista_anidada))