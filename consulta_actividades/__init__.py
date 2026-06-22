"""
Paquete: Consulta de Actividades

Permite consultar eventos programados por fecha, lugar
o palabra clave, mostrando informacion de horario y capacidad.
"""

from .datos import obtener_coleccion_eventos
from .logica import (
    obtener_eventos_por_fecha,
    obtener_todas_fechas,
    obtener_eventos_por_lugar,
    buscar_eventos_palabra_clave,
    obtener_proximos_eventos
)

