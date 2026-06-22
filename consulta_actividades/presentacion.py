from consulta_actividades.logica import (
    obtener_eventos_por_fecha,
    obtener_todas_fechas,
    obtener_eventos_por_lugar,
    buscar_eventos_palabra_clave,
    obtener_proximos_eventos
)


def formatear_fecha(fecha):
    #Convierte fecha ISO YYYY-MM-DD a DD-MM-YYYY para mostrarla.
    try:
        partes = fecha.replace(" ", "-").split("-")
        if len(partes) == 3:
            return f"{partes[2]}-{partes[1]}-{partes[0]}"
    except Exception:
        pass
    return fecha


def mostrar_menu():
    #Muestra el menu de consulta de actividades.
    print("\n" + "="*60)
    print("CONSULTA DE ACTIVIDADES")
    print("="*60)
    print("1. Ver proximos eventos")
    print("2. Ver eventos de una fecha especifica")
    print("3. Ver todas las fechas disponibles")
    print("4. Buscar eventos por lugar")
    print("5. Buscar eventos por palabra clave")
    print("6. Volver al menu principal")
    print("="*60)


def opcion_eventos_fecha():
    #Permite ver eventos de una fecha especifica.
    #Pide una fecha en formato local, la valida y la convierte al formato que usa la búsqueda interna.
    print("\nIngrese la fecha (DD-MM-YYYY, ej: 15-07-2026):")
    try:
        fecha = input("Fecha> ").strip().replace(" ", "-")
        
        if not fecha:
            print("Error: La fecha no puede estar vacia")
            return
        
        if len(fecha) != 10 or fecha[2] != '-' or fecha[5] != '-':
            print("Error: Formato invalido. Use DD-MM-YYYY")
            return
        
        dia, mes, anio = fecha.split("-")
        fecha_iso = f"{anio}-{mes}-{dia}"
        eventos = obtener_eventos_por_fecha(fecha_iso)
        
        if eventos:
            print(f"\nEventos para {fecha}:")
            for idx, evento in enumerate(eventos, 1):
                print(f"\n  {idx}. {evento['titulo']}")
                print(f"     Hora: {evento['hora']}")
                print(f"     Lugar: {evento['lugar']}")
                print(f"     Artista: {evento['artista']}")
                print(f"     Entradas: {evento['entradas_disponibles']}/{evento['capacidad']}")
        else:
            print(f"No hay eventos para {fecha}")
    except Exception as e:
        print(f"Error al consultar eventos: {str(e)}")


def opcion_ver_fechas():
    #Muestra todas las fechas con eventos disponibles.
    print("\nFechas con eventos disponibles:")
    try:
        fechas = obtener_todas_fechas()
        
        if fechas:
            for idx, fecha in enumerate(fechas, 1):
                print(f"  {idx}. {formatear_fecha(fecha)}")
        else:
            print("No hay fechas disponibles")
    except Exception as e:
        print(f"Error al obtener fechas: {str(e)}")


def opcion_buscar_lugar():
    #Permite buscar eventos por lugar.
    print("\nIngrese el nombre del lugar (ej: Estadio Central):")
    try:
        lugar = input("Lugar> ").strip()
        
        if not lugar:
            print("Error: El lugar no puede estar vacio")
            return
        
        eventos = obtener_eventos_por_lugar(lugar)
        
        if eventos:
            print(f"\nEventos en {lugar}:")
            for idx, evento in enumerate(eventos, 1):
                print(f"\n  {idx}. {evento['titulo']}")
                print(f"     Fecha: {formatear_fecha(evento['fecha'])}")
                print(f"     Hora: {evento['hora']}")
                print(f"     Artista: {evento['artista']}")
                print(f"     Entradas: {evento['entradas_disponibles']}/{evento['capacidad']}")
        else:
            print(f"No hay eventos en '{lugar}'")
    except Exception as e:
        print(f"Error al buscar por lugar: {str(e)}")


def opcion_buscar_palabra():
    #Permite buscar eventos por palabra clave.
    print("\nIngrese palabra clave a buscar (ej: Rock):")
    try:
        palabra = input("Palabra> ").strip()
        
        if not palabra:
            print("Error: La palabra clave no puede estar vacia")
            return
        
        eventos = buscar_eventos_palabra_clave(palabra)
        
        if eventos:
            print(f"\nEventos encontrados con '{palabra}':")
            for idx, evento in enumerate(eventos, 1):
                print(f"\n  {idx}. {evento['titulo']}")
                print(f"     Fecha: {formatear_fecha(evento['fecha'])}")
                print(f"     Lugar: {evento['lugar']}")
                print(f"     Entradas: {evento['entradas_disponibles']}/{evento['capacidad']}")
        else:
            print(f"No hay eventos con '{palabra}'")
    except Exception as e:
        print(f"Error al buscar: {str(e)}")


def opcion_proximos():
    #Muestra los proximos eventos programados.
    print("\nProximos eventos:")
    try:
        eventos = obtener_proximos_eventos(10)
        
        if eventos:
            for idx, evento in enumerate(eventos, 1):
                print(f"\n  {idx}. {evento['titulo']}")
                print(f"     Fecha/Hora: {formatear_fecha(evento['fecha'])} a las {evento['hora']}")
                print(f"     Lugar: {evento['lugar']}")
                print(f"     Entradas: {evento['entradas_disponibles']}/{evento['capacidad']}")
        else:
            print("No hay eventos disponibles")
    except Exception as e:
        print(f"Error al obtener proximos eventos: {str(e)}")


def ejecutar():
    #Bucle principal de la aplicacion de actividades.
    while True:
        try:
            mostrar_menu()
            opcion = input("\nSeleccione una opcion (1-6): ").strip()
            
            if opcion == "1":
                opcion_proximos()
            elif opcion == "2":
                opcion_eventos_fecha()
            elif opcion == "3":
                opcion_ver_fechas()
            elif opcion == "4":
                opcion_buscar_lugar()
            elif opcion == "5":
                opcion_buscar_palabra()
            elif opcion == "6":
                return
            else:
                print("Error: Opcion no valida")
        except KeyboardInterrupt:
            print("\n\nRegresando al menu principal...")
            return
        except Exception as e:
            print(f"Error inesperado: {str(e)}")
