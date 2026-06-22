"""
Paquete: Consulta de Contactos

Permite buscar contactos por nombre o palabra clave,
mostrando telefono y correo electronico asociado.
"""

from .datos import obtener_coleccion_contactos
from .logica import (
    buscar_contacto_por_nombre,
    buscar_contactos_por_palabra,
    obtener_todos_nombres
)

