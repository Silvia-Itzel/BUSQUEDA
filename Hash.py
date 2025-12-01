def busqueda_hash(tabla, clave):
    if clave in tabla:
        return tabla[clave]
    return None

# Ejemplo para probar
if __name__ == "__main__":
    tabla = {
        "A001": "María",
        "A002": "Maxi",
        "A003": "Itzy",
        "A004": "Leo"
    }

    print("Claves disponibles:", list(tabla.keys()))
    clave = input("Ingresa la clave a buscar: ")
    resultado = busqueda_hash(tabla, clave)

    if resultado is not None:
        print("Valor encontrado:", resultado)
    else:
        print("Clave no encontrada")
