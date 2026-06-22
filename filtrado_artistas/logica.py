from filtrado_artistas.datos import obtener_coleccion_canciones


def obtener_lista_artistas():
    #Retorna la lista de artistas ordenados alfabeticamente.#
    try:
        coleccion = obtener_coleccion_canciones()  # carga la coleccion de canciones
        return sorted(list(coleccion.keys()))  # lista de artistas ordenada
    except Exception as e:
        print(f"Error al obtener artistas: {str(e)}")
        return []


def obtener_canciones_artista(nombre_artista):
    """Obtiene todas las canciones de un artista especifico."""
    try:
        if not isinstance(nombre_artista, str) or not nombre_artista.strip():
            return []  # valida el nombre del artista

        coleccion = obtener_coleccion_canciones()  # datos de canciones por artista
        return coleccion.get(nombre_artista, [])  # lista de canciones del artista
    except Exception as e:
        print(f"Error al obtener canciones: {str(e)}")
        return []


def buscar_artistas_por_palabra(palabra_clave):
    #Busca artistas que contengan la palabra clave.
    try:
        if not isinstance(palabra_clave, str) or not palabra_clave.strip():
            return []  # entrada invalida

        artistas = obtener_lista_artistas()  # lista de artistas
        palabra_lower = palabra_clave.lower()  # búsqueda case-insensitive

        resultados = [a for a in artistas if palabra_lower in a.lower()]  # filtra artistas por palabra
        return resultados
    except Exception as e:
        print(f"Error al buscar artistas: {str(e)}")
        return []


def contar_canciones_artista(nombre_artista):
    #Cuenta la cantidad de canciones de un artista.
    try:
        canciones = obtener_canciones_artista(nombre_artista)  # obtiene canciones del artista
        return len(canciones)  # cantidad de canciones
    except Exception as e:
        print(f"Error al contar canciones: {str(e)}")
        return 0


def calcular_duracion_total(nombre_artista):
    #Calcula la duracion total de todas las canciones de un artista.
    try:
        canciones = obtener_canciones_artista(nombre_artista)  # canciones del artista
        total_segundos = 0

        for cancion in canciones:
            duracion = cancion.get("duracion", "0:00")  # duracion esperada MM:SS
            partes = duracion.split(":")
            minutos = int(partes[0]) if partes else 0  # parte de minutos
            segundos = int(partes[1]) if len(partes) > 1 else 0  # parte de segundos
            total_segundos += minutos * 60 + segundos  # acumula segundos

        minutos_totales = total_segundos // 60  # calcula minutos totales
        segundos_restantes = total_segundos % 60  # calcula segundos restantes
        return f"{minutos_totales}:{segundos_restantes:02d}"
    except Exception as e:
        print(f"Error al calcular duracion: {str(e)}")
        return "0:00"
