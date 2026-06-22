from consulta_contactos.presentacion import ejecutar as ejecutar_contactos
from consulta_actividades.presentacion import ejecutar as ejecutar_actividades
from filtrado_artistas.presentacion import ejecutar as ejecutar_artistas


def mostrar_menu_principal():
    #Muestra el menu principal del programa.
    print("\n" + "="*60)
    print("CONSULTA DE COLECCIONES Y LIBRERIAS")
    print("="*60)
    print("Seleccione una aplicacion:")
    print("1. Consulta de Contactos")
    print("2. Consulta de Actividades")
    print("3. Filtrado de Canciones por Artista")
    print("4. Salir del programa")
    print("="*60)


def ejecutar_programa_principal():
    #Bucle principal del programa.
    while True:
        try:
            mostrar_menu_principal()
            opcion = input("\nSeleccione una opcion (1-4): ").strip()
            
            if opcion == "1":
                ejecutar_contactos()
            elif opcion == "2":
                ejecutar_actividades()
            elif opcion == "3":
                ejecutar_artistas()
            elif opcion == "4":
                print("\nsaliendo...")
                break
            else:
                print("Error: Opcion no valida. Ingrese un numero entre 1 y 4")
        except KeyboardInterrupt:
            print("\n\nPrograma interrumpido por el usuario. Saliendo...")
            break
        except ImportError as e:
            print(f"Error al importar modulos: {str(e)}")
            print("Verifica que todas las carpetas esten presentes")
            break
        except Exception as e:
            print(f"Error inesperado: {str(e)}")


if __name__ == "__main__":
    ejecutar_programa_principal()
