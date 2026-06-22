# Consulta de Colecciones y Librerías

Este proyecto presenta un programa en Python con tres módulos de consulta separados
por capas de datos, lógica y presentación. La aplicación demuestra manejo de listas
y diccionarios, búsquedas y filtrados en consola.

## Módulos principales

- `consulta_contactos`: búsqueda y listado de contactos.
- `consulta_actividades`: búsqueda de eventos por fecha, lugar y palabra clave.
- `filtrado_artistas`: listado de canciones por artista y estadísticas.

## Tipos de archivos

- Los archivos llamados `datos.py` almacenan los datos usados en cada módulo:
  - [consulta_actividades/datos.py](consulta_actividades/datos.py)
- Los archivos `logica.py` manejan la lógica de negocio y las búsquedas:
  - [filtrado_artistas/logica.py#L9](filtrado_artistas/logica.py#L4) (obtener lista de artistas y búsquedas)
- Los archivos `presentacion.py` controlan lo que se muestra en terminal y el menú:
  - [filtrado_artistas/presentacion.py#L8](filtrado_artistas/presentacion.py#L4)
- [main.py#L11](main.py#L6) es el punto de entrada del proyecto, donde se inicia el menú principal
  y se enlazan las tres aplicaciones.

## Estructura del proyecto

- `main.py`: punto de entrada.
- `consulta_contactos/`: capa de datos, lógica y presentación para contactos.
- `consulta_actividades/`: capa de datos, lógica y presentación para actividades.
- `filtrado_artistas/`: capa de datos, lógica y presentación para artistas.
