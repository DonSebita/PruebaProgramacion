from consulta_contactos.logica import (
    buscar_contacto_por_nombre,
    buscar_contactos_por_palabra,
    obtener_todos_nombres
)


def mostrar_menu():
    #Muestra el menu de consulta de contactos.
    print("\n" + "="*60)
    print("CONSULTA DE CONTACTOS")
    print("="*60)
    print("1. Buscar contacto por nombre")
    print("2. Buscar contacto por palabra clave")
    print("3. Ver todos los contactos")
    print("4. Volver al menu principal")
    print("="*60)


def opcion_buscar_nombre():
    #Permite buscar un contacto por nombre exacto.
    print("\nIngrese el nombre del contacto (ej: Juan Garcia):")
    try:
        nombre = input("Nombre> ").strip()
        
        if not nombre:
            print("Error: El nombre no puede estar vacio")
            return
        
        contacto = buscar_contacto_por_nombre(nombre)
        
        if contacto:
            print(f"\nContacto encontrado:")
            print(f"  Nombre: {nombre}")
            print(f"  Telefono: {contacto['telefono']}")
            print(f"  Correo: {contacto['correo']}")
        else:
            print(f"No se encontro contacto con el nombre '{nombre}'")
    except Exception as e:
        print(f"Error al buscar contacto: {str(e)}")


def opcion_buscar_palabra():
    #Permite buscar contactos por palabra clave.
    print("\nIngrese palabra clave a buscar (ej: Garcia):")
    try:
        palabra = input("Palabra> ").strip()
        
        if not palabra:
            print("Error: La palabra clave no puede estar vacia")
            return
        
        resultados = buscar_contactos_por_palabra(palabra)
        
        if resultados:
            print(f"\nSe encontraron {len(resultados)} contacto(s):")
            for nombre, datos in sorted(resultados.items()):
                print(f"\n  {nombre}")
                print(f"    Telefono: {datos['telefono']}")
                print(f"    Correo: {datos['correo']}")
        else:
            print(f"No se encontraron contactos con '{palabra}'")
    except Exception as e:
        print(f"Error al buscar: {str(e)}")


def opcion_ver_todos():
    #Muestra todos los contactos disponibles y permite seleccionar uno.
    print("\nContactos disponibles:")
    try:
        nombres = obtener_todos_nombres()
        
        if not nombres:
            print("No hay contactos disponibles")
            return

        for idx, nombre in enumerate(nombres, 1):
            print(f"  {idx}. {nombre}")

        while True:
            print("\nSeleccione un numero para ver detalle, 0 para volver o M para menu principal:")
            opcion = input("> ").strip().lower()

            if opcion == "0":
                return
            if opcion == "m":
                raise KeyboardInterrupt()

            if opcion.isdigit():
                indice = int(opcion)
                if 1 <= indice <= len(nombres):
                    nombre_seleccionado = nombres[indice - 1]
                    contacto = buscar_contacto_por_nombre(nombre_seleccionado)
                    if contacto:
                        print(f"\nContacto seleccionado:")
                        print(f"  Nombre: {nombre_seleccionado}")
                        print(f"  Telefono: {contacto['telefono']}")
                        print(f"  Correo: {contacto['correo']}")
                    else:
                        print("Contacto no encontrado en la coleccion")
                    return
                else:
                    print("Error: Numero fuera de rango")
            else:
                print("Error: Ingrese un numero valido, 0 para volver o M para menu")
    except KeyboardInterrupt:
        raise
    except Exception as e:
        print(f"Error al obtener contactos: {str(e)}")


def ejecutar():
    #Bucle principal de la aplicacion de contactos.
    while True:
        try:
            mostrar_menu()
            opcion = input("\nSeleccione una opcion (1-4): ").strip()
            
            if opcion == "1":
                opcion_buscar_nombre()
            elif opcion == "2":
                opcion_buscar_palabra()
            elif opcion == "3":
                opcion_ver_todos()
            elif opcion == "4":
                return
            else:
                print("Error: Opcion no valida")
        except KeyboardInterrupt:
            print("\n\nRegresando al menu principal...")
            return
        except Exception as e:
            print(f"Error inesperado: {str(e)}")
