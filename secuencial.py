def busqueda_secuencial(lista, objetivo):
    for i in range(len(lista)):
        if lista[i] == objetivo:
            return i
    return -1

# Ejemplo para probar
if __name__ == "__main__":
    lista = [15, 8, 22, 5, 19, 3]
    print("Lista:", lista)
    objetivo = int(input("Número a buscar: "))
    resultado = busqueda_secuencial(lista, objetivo)

    if resultado != -1:
        print(f"Encontrado en la posición {resultado}")
    else:
        print("No encontrado")
