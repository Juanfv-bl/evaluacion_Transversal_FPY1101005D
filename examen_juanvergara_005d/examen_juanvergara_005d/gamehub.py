def buscar_codigo(diccionario, codigo):
    if codigo in diccionario:
        return True
    else:
        return False


def validar_texto(texto):
    if texto.strip() == "":
        return False
    else:
        return True


def validar_clasificacion(clasificacion):
    if clasificacion == "E" or clasificacion == "T" or clasificacion == "M":
        return True
    else:
        return False


def validar_precio(texto):
    try:
        numero = int(texto)
        if numero > 0:
            return True
        else:
            return False
    except ValueError:
        return False


def validar_stock(texto):
    try:
        numero = int(texto)
        if numero >= 0:
            return True
        else:
            return False
    except ValueError:
        return False


def mostrar_menu():
    print("========== MENU PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if opcion >= 1 and opcion <= 6:
                return opcion
            print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")


def stock_plataforma(juegos, inventario, plataforma):
    total = 0
    for codigo in juegos:
        datos = juegos[codigo]
        if datos[1].lower() == plataforma.lower():
            total = total + inventario[codigo][1]
    print("El total de stock disponibles es:", total)


def busqueda_precio(juegos, inventario, p_min, p_max):
    resultados = []
    for codigo in inventario:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if precio >= p_min and precio <= p_max and stock != 0:
            titulo = juegos[codigo][0]
            resultados.append(titulo + "-" + codigo)
    resultados.sort()
    if len(resultados) == 0:
        print("No hay juegos en ese rango de precios.")
    else:
        print("Los juegos encontrados son:", resultados)


def actualizar_precio(inventario, codigo, nuevo_precio):
    if buscar_codigo(inventario, codigo):
        inventario[codigo][0] = nuevo_precio
        return True
    return False


def agregar_juego(juegos, inventario, codigo, titulo, plataforma,
                   genero, clasificacion, multiplayer_texto, editor,
                   precio, stock):
    if buscar_codigo(juegos, codigo):
        return False
    multiplayer = multiplayer_texto.lower() == "s"
    juegos[codigo] = [titulo, plataforma, genero, clasificacion, multiplayer, editor]
    inventario[codigo] = [precio, stock]
    return True


def eliminar_juego(juegos, inventario, codigo):
    if buscar_codigo(juegos, codigo):
        juegos.pop(codigo)
        inventario.pop(codigo)
        return True
    return False


def main():
    juegos = {
        'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
        'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
        'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
        'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
        'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
        'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    }
    inventario = {
        'G001': [9990, 7],
        'G002': [19990, 0],
        'G003': [42990, 3],
        'G004': [14990, 5],
        'G005': [17990, 9],
        'G006': [39990, 2],
    }

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            plataforma = input("Ingrese plataforma a consultar: ")
            stock_plataforma(juegos, inventario, plataforma)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio minimo: "))
                    p_max = int(input("Ingrese precio maximo: "))
                    break
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(juegos, inventario, p_min, p_max)

        elif opcion == 3:
            respuesta = "s"
            while respuesta == "s":
                codigo = input("Ingrese codigo del juego: ").upper()
                try:
                    nuevo_precio_texto = input("Ingrese nuevo precio: ")
                    if not validar_precio(nuevo_precio_texto):
                        print("Debe ingresar un numero entero positivo")
                    else:
                        nuevo_precio = int(nuevo_precio_texto)
                        if actualizar_precio(inventario, codigo, nuevo_precio):
                            print("Precio actualizado")
                        else:
                            print("El codigo no existe")
                except ValueError:
                    print("Debe ingresar un numero entero")
                respuesta = input("Desea actualizar otro precio (s/n)?: ").lower()

        elif opcion == 4:
            codigo = input("Ingrese codigo del juego: ").upper()
            titulo = input("Ingrese titulo: ")
            plataforma = input("Ingrese plataforma: ")
            genero = input("Ingrese genero: ")
            clasificacion = input("Ingrese clasificacion: ")
            multiplayer_texto = input("Es multiplayer? (s/n): ")
            editor = input("Ingrese editor: ")
            precio_texto = input("Ingrese precio: ")
            stock_texto = input("Ingrese stock: ")

            if not validar_texto(codigo):
                print("Codigo invalido")
            elif not validar_texto(titulo):
                print("Titulo invalido")
            elif not validar_texto(plataforma):
                print("Plataforma invalida")
            elif not validar_texto(genero):
                print("Genero invalido")
            elif not validar_clasificacion(clasificacion):
                print("Clasificacion invalida")
            elif not validar_texto(editor):
                print("Editor invalido")
            elif not validar_precio(precio_texto):
                print("Precio invalido")
            elif not validar_stock(stock_texto):
                print("Stock invalido")
            else:
                agregado = agregar_juego(juegos, inventario, codigo, titulo,
                                          plataforma, genero, clasificacion,
                                          multiplayer_texto, editor,
                                          int(precio_texto), int(stock_texto))
                if agregado:
                    print("Juego agregado")
                else:
                    print("El codigo ya existe")

        elif opcion == 5:
            codigo = input("Ingrese codigo del juego a eliminar: ").upper()
            if eliminar_juego(juegos, inventario, codigo):
                print("Juego eliminado")
            else:
                print("El codigo no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


main()