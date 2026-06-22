from consulta_actividades.datos import obtener_coleccion_eventos


def obtener_eventos_por_fecha(fecha):
    #Filtra la coleccion de eventos por una fecha especifica.
    try:
        if not isinstance(fecha, str) or not fecha.strip():
            return []  # valida la fecha en formato texto

        coleccion = obtener_coleccion_eventos()  # carga eventos
        return [e for e in coleccion if e['fecha'] == fecha]  # eventos que coinciden con la fecha
    except Exception as e:
        print(f"Error al filtrar por fecha: {str(e)}")
        return []


def obtener_todas_fechas():
    #Extrae todas las fechas únicas de la coleccion de eventos.
    try:
        coleccion = obtener_coleccion_eventos()  # carga eventos
        fechas = set(e['fecha'] for e in coleccion)  # elimina duplicados
        return sorted(list(fechas))  # devuelve fechas ordenadas
    except Exception as e:
        print(f"Error al obtener fechas: {str(e)}")
        return []


def obtener_eventos_por_lugar(lugar):
    #Filtra eventos por lugar usando búsqueda case-insensitive.
    try:
        if not isinstance(lugar, str) or not lugar.strip():
            return []  # valida el lugar

        coleccion = obtener_coleccion_eventos()  # carga eventos
        lugar_lower = lugar.lower()  # lugar sin mayúsculas
        return [e for e in coleccion if lugar_lower in e['lugar'].lower()]  # eventos en ese lugar
    except Exception as e:
        print(f"Error al filtrar por lugar: {str(e)}")
        return []


def buscar_eventos_palabra_clave(palabra_clave):
    #Busca palabra clave en titulo o lugar de cada evento.
    try:
        if not isinstance(palabra_clave, str) or not palabra_clave.strip():
            return []  # entrada invalida

        coleccion = obtener_coleccion_eventos()  # carga eventos
        palabra_lower = palabra_clave.lower()  # palabra en minusculas

        resultados = [
            e for e in coleccion
            if palabra_lower in e['titulo'].lower() or palabra_lower in e['lugar'].lower()  # busca en titulo y lugar
        ]
        return resultados
    except Exception as e:
        print(f"Error al buscar por palabra clave: {str(e)}")
        return []


def obtener_proximos_eventos(cantidad=10):
    #Devuelve los proximos eventos ordenados por fecha.
    try:
        coleccion = obtener_coleccion_eventos()  # carga eventos
        eventos_ordenados = sorted(coleccion, key=lambda x: x['fecha'])  # ordena por fecha
        return eventos_ordenados[:cantidad]  # retorna la cantidad solicitada
    except Exception as e:
        print(f"Error al obtener proximos eventos: {str(e)}")
        return []
