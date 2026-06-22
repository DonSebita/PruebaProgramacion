from filtrado_artistas.logica import (obtener_lista_artistas,obtener_canciones_artista,buscar_artistas_por_palabra,contar_canciones_artista,calcular_duracion_total)

## Muestra el menu de filtrado de artistas.
def mostrar_menu():
    
    print("\n" + "="*60)
    print("FILTRADO DE CANCIONES POR ARTISTA")
    print("="*60)
    print("1. Ver canciones de un artista")
    print("2. Buscar artista por nombre")
    print("3. Ver todos los artistas")
    print("4. Ver estadisticas de un artista")
    print("5. Volver al menu principal")
    print("="*60)


def opcion_ver_canciones():
    #Permite ver todas las canciones de un artista.
    print("\nIngrese el nombre del artista (ej: The Beatles):")
    try:
        nombre_artista = input("Artista> ").strip()
        
        if not nombre_artista:
            print("Error: El nombre del artista no puede estar vacio")
            return
        
        canciones = obtener_canciones_artista(nombre_artista)
        
        if canciones:
            print(f"\nCanciones de {nombre_artista}:")
            for idx, cancion in enumerate(canciones, 1):
                print(f"\n  {idx}. {cancion['titulo']}")
                print(f"     Album: {cancion['album']}")
                print(f"     Anio: {cancion['anio']}")
                print(f"     Duracion: {cancion['duracion']}")
        else:
            print(f"No se encontro artista '{nombre_artista}'")
    except Exception as e:
        print(f"Error al ver canciones: {str(e)}")


def opcion_buscar_artista():
    #Permite buscar artistas por palabra clave.
    print("\nIngrese palabra clave a buscar (ej: Bowie):")
    try:
        palabra = input("Palabra> ").strip()
        
        if not palabra:
            print("Error: La palabra clave no puede estar vacia")
            return
        
        resultados = buscar_artistas_por_palabra(palabra)
        
        if resultados:
            print(f"\nSe encontraron {len(resultados)} artista(s):")
            for idx, artista in enumerate(resultados, 1):
                cantidad = contar_canciones_artista(artista)
                print(f"  {idx}. {artista} ({cantidad} canciones)")
        else:
            print(f"No se encontraron artistas con '{palabra}'")
    except Exception as e:
        print(f"Error al buscar: {str(e)}")


def opcion_ver_todos():
    #Muestra todos los artistas disponibles.
    print("\nArtistas disponibles:")
    try:
        artistas = obtener_lista_artistas()
        
        if artistas:
            for idx, artista in enumerate(artistas, 1):
                cantidad = contar_canciones_artista(artista)
                print(f"  {idx}. {artista} ({cantidad} canciones)")
        else:
            print("No hay artistas disponibles")
    except Exception as e:
        print(f"Error al obtener artistas: {str(e)}")


def opcion_estadisticas():
    #Muestra estadisticas de un artista.
    print("\nIngrese el nombre del artista (ej: David Bowie):")
    try:
        nombre_artista = input("Artista> ").strip()
        
        if not nombre_artista:
            print("Error: El nombre del artista no puede estar vacio")
            return
        
        canciones = obtener_canciones_artista(nombre_artista)
        
        if canciones:
            cantidad = contar_canciones_artista(nombre_artista)
            duracion = calcular_duracion_total(nombre_artista)
            anios = sorted(set(c['anio'] for c in canciones))
            
            print(f"\nEstadisticas de {nombre_artista}:")
            print(f"  Total de canciones: {cantidad}")
            print(f"  Duracion total: {duracion}")
            print(f"  Anos de publicacion: {', '.join(map(str, anios))}")
        else:
            print(f"No se encontro artista '{nombre_artista}'")
    except Exception as e:
        print(f"Error al obtener estadisticas: {str(e)}")


def ejecutar():
    #Bucle principal de la aplicacion de artistas.
    while True:
        try:
            mostrar_menu()
            opcion = input("\nSeleccione una opcion (1-5): ").strip()
            
            if opcion == "1":
                opcion_ver_canciones()
            elif opcion == "2":
                opcion_buscar_artista()
            elif opcion == "3":
                opcion_ver_todos()
            elif opcion == "4":
                opcion_estadisticas()
            elif opcion == "5":
                return
            else:
                print("Error: Opcion no valida")
        except KeyboardInterrupt:
            print("\n\nRegresando al menu principal...")
            return
        except Exception as e:
            print(f"Error inesperado: {str(e)}")
