def busqueda_binaria(lista, objetivo):
    inicio = 0
    fin = len(lista) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista[medio] == objetivo:
            return medio
        elif lista[medio] < objetivo:
            inicio = medio + 1
        else:
            fin = medio - 1

    return -1

# Ejemplo para probar
if __name__ == "__main__":
    lista = [3, 5, 8, 10, 15, 22, 30]
    print("Lista ordenada:", lista)
    objetivo = int(input("Número a buscar: "))
    resultado = busqueda_binaria(lista, objetivo)

    if resultado != -1:
        print(f"Encontrado en la posición {resultado}")
    else:
        print("No encontrado")
