PROYECTO PYTHON - CONSULTA DE COLECCIONES Y LIBRERIAS
======================================================

Este proyecto presenta un programa en Python con tres módulos de consulta separados
por capas de datos, lógica y presentación. La aplicación demuestra manejo de listas
y diccionarios, búsquedas y filtrados en consola.

Módulos principales:
- `consulta_contactos`: búsqueda y listado de contactos.
- `consulta_actividades`: búsqueda de eventos por fecha, lugar y palabra clave.
- `filtrado_artistas`: listado de canciones por artista y estadísticas.

Tipos de archivos:
- Los archivos llamados "datos.py" son los archivos que almacenan los [datos](consulta_actividades/datos.py) a usarse dentro de las diferentes capas del proyecto
- A su vez los archivos "logica.py" como indica su nombre manejan toda la logica que se requiere para la petición que se le ha realizado por ejemplo la [busquedas de artistas](filtrado_artistas/logica.py)
- [Presentacion](filtrado_artistas/presentacion.py) en cada capa es solo lo que se muestra en terminal para que el usuario pueda seleccionar las diferentes opciones, tambien se usan try except para el manejo de errores
- Por ultimo esta [main.py](main.py) que es el punto de entrada del proyecto, es donde se inicia todo, cuenta con las 3 capas principales, con consulta de actividades, consulta contactos y con filtrado de artistas

Estructura del proyecto:
- `main.py`: punto de entrada.
- `consulta_contactos/`: capa de datos, lógica y presentación para contactos.
- `consulta_actividades/`: capa de datos, lógica y presentación para actividades.
- `filtrado_artistas/`: capa de datos, lógica y presentación para artistas.
