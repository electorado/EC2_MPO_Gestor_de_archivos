import os
# Importamos todas las funciones necesarias desde el módulo creado
from funciones_gestor import (
    imprimir_menu,
    recibir_opcion,
    listar_contenido,
    crear_directorio,
    crear_archivo,
    escribir_en_archivo,
    eliminar_elemento,
    mostrar_informacion,
    crear_archivos_prueba
)

# --- CONFIGURACIÓN DE CARPETAS ---
# Carpeta raíz donde se guardarán todos los directorios del proyecto.
carpeta_raiz = "data"
# Carpeta de ejemplo, dentro de la raíz.
carpeta_ejemplo = os.path.join(carpeta_raiz, "RockLatino_90s_00s")


def main():
    """
    Función principal que gestiona la configuración inicial y el bucle del menú.
    """

    menu_principal = """
*** GESTOR DE ARCHIVOS ***
-----------------------------------------
1. Listar contenido del directorio actual
2. Crear un nuevo directorio
3. Crear un archivo de texto
4. Escribir texto en un archivo existente
5. Eliminar un archivo o directorio
6. Mostrar información del archivo/carpeta
7. Salir
"""

    # --- 1. CONFIGURACIÓN DE LA CARPETA RAÍZ ('data') ---
    if not os.path.exists(carpeta_raiz):
        try:
            os.mkdir(carpeta_raiz)
            print(f"Inicializando: Carpeta raíz '{carpeta_raiz}' creada.")
        except OSError as e:
            print(f"ERROR CRÍTICO: No se pudo crear la carpeta raíz '{carpeta_raiz}'. {e}")
            return

    # --- 2. CONFIGURACIÓN DE LA CARPETA ESPECÍFICA ('data/RockLatino_90s_00s') ---
    carpeta_existe = os.path.exists(carpeta_ejemplo)

    if not carpeta_existe:
        try:
            os.mkdir(carpeta_ejemplo)
            print(f"Inicializando: Proyecto base '{carpeta_ejemplo}' creado.")
        except OSError as e:
            print(f"ERROR CRÍTICO: No se pudo crear el proyecto base '{carpeta_ejemplo}'. {e}")
            return

    # 3. Cambiar al Directorio de Trabajo
    try:
        os.chdir(carpeta_ejemplo)
    except OSError as e:
        print(f"ERROR CRÍTICO: No se pudo acceder a la carpeta '{carpeta_ejemplo}'. {e}")
        return

    # 4. Cargar Archivos de Prueba SOLO si la carpeta fue creada ahora
    if not carpeta_existe:
        crear_archivos_prueba(os.getcwd())
    else:
        print(f"\nBienvenido/a. Ya estás dentro del gestor.")

    # --- 5. Bucle principal del menú ---
    opcion = 0
    while opcion != 7:
        imprimir_menu(menu_principal)
        opcion = recibir_opcion(1, 7)

        if opcion == 1:
            listar_contenido()
        elif opcion == 2:
            crear_directorio()
        elif opcion == 3:
            crear_archivo()
        elif opcion == 4:
            escribir_en_archivo()
        elif opcion == 5:
            eliminar_elemento()
        elif opcion == 6:
            mostrar_informacion()
        elif opcion == 7:
            print("\n--- Saliendo de la aplicación. ¡Hasta pronto! ---")


# Bloque de ejecución principal
if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR INESPERADO] El programa falló: {e}")