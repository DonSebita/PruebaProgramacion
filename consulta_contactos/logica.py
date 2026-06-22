from consulta_contactos.datos import obtener_coleccion_contactos


def buscar_contacto_por_nombre(nombre):
    #Busca un contacto en la coleccion por nombre exacto.
    try:
        if not isinstance(nombre, str) or not nombre.strip():
            return None  # valida que el nombre sea texto y no este vacio

        coleccion = obtener_coleccion_contactos()  # carga la coleccion de contactos
        return coleccion.get(nombre)  # devuelve datos del contacto o None
    except Exception as e:
        print(f"Error al buscar contacto: {str(e)}")
        return None


def buscar_contactos_por_palabra(palabra_clave):
    #Busca contactos que contengan la palabra clave en el nombre.
    try:
        if not isinstance(palabra_clave, str) or not palabra_clave.strip():
            return {}  # entrada invalida devuelve diccionario vacio

        coleccion = obtener_coleccion_contactos()  # datos de contactos
        palabra_lower = palabra_clave.lower()  # busqueda case-insensitive

        resultados = {
            nombre: datos
            for nombre, datos in coleccion.items()
            if palabra_lower in nombre.lower()  # filtra nombres por palabra
        }
        return resultados
    except Exception as e:
        print(f"Error al buscar por palabra clave: {str(e)}")
        return {}


def obtener_todos_nombres():
    #Obtiene todos los nombres de la coleccion ordenados alfabeticamente.
    try:
        coleccion = obtener_coleccion_contactos()  # carga contactos
        return sorted(list(coleccion.keys()))  # lista ordenada de nombres
    except Exception as e:
        print(f"Error al obtener nombres: {str(e)}")
        return []
