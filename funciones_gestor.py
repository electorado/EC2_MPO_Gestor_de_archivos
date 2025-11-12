import os
from datetime import datetime


# --- FUNCIONES DE UTILIDAD DE MENÚ ---
def imprimir_menu(menu):
    print(menu)

def recibir_opcion(min_val, max_val):
    opcion = 0
    valida = False
    while not valida:
        try:
            opcion = int(input(f"\nSelecciona una opción ({min_val}-{max_val}): "))
            if opcion < min_val or opcion > max_val:
                print("Opción fuera de rango. Intenta de nuevo.")
            else:
                valida = True
        except ValueError:
            print("Entrada inválida. Por favor, introduce un número.")
    return opcion

# --- FUNCIONES DE GESTIÓN DE ARCHIVOS ---
def listar_contenido():
    cwd = os.getcwd()
    print(f"\nDirectorio actual: {cwd}")

    try:
        elementos = os.listdir(cwd)
    except Exception as e:
        print(e)
        return

    if not elementos:
        print("El directorio está vacío.")
        return

    contenido = {
        "archivos": [],
        "directorios": []
    }

    for elem in elementos:
        path = os.path.join(cwd, elem)
        if os.path.isdir(path):
            contenido["directorios"].append(elem)
        else:
            contenido["archivos"].append(elem)

    if contenido["directorios"]:
        print("\n--- Carpetas ---")
        for d in contenido["directorios"]:
            print(f"[DIR] {d}")

    if contenido["archivos"]:
        print("\n--- Archivos ---")
        for f in contenido["archivos"]:
            print(f"[FILE] {f}")

def crear_directorio():
    nombre = input("Introduce el nombre del nuevo directorio: ")
    path = os.path.join(os.getcwd(), nombre)

    try:
        os.mkdir(path)
        print(f"Directorio '{nombre}' creado con éxito.")

    except Exception as e:
        print(f"ERROR: No se pudo crear el directorio: {e}")

def crear_archivo():
    nombre = input("Nombre del archivo (ej: cancion.txt): ")
    path = os.path.join(os.getcwd(), nombre)

    try:
        if os.path.exists(path):
            print(f"ERROR: El archivo o directorio '{nombre}' ya existe.")
        else:
            texto = input("Introduce el contenido inicial:\n")

            with open(path, "w", encoding="utf-8") as f:
                f.write(texto)

            print(f"Archivo '{nombre}' creado y contenido guardado.")

    except Exception as e:
        print(f"ERROR: No se pudo crear/escribir el archivo: {e}")

def escribir_en_archivo():
    nombre = input("Nombre del archivo donde escribir: ")
    path = os.path.join(os.getcwd(), nombre)

    try:
        nuevo_texto = input("Texto a añadir al final:\n")

        with open(path, "a", encoding="utf-8") as f:
            f.write('\n' + nuevo_texto)

        print("Texto añadido correctamente.")

    except Exception as e:
        print(f"ERROR: No se pudo escribir en el archivo: {e}")

def eliminar_elemento():
    """
    Elimina un archivo o directorio. Solo puede eliminar directorios vacíos (os.rmdir).
    """
    nombre = input("Introduce el archivo/carpeta a ELIMINAR: ")
    path = os.path.join(os.getcwd(), nombre)

    try:
        if os.path.isdir(path):
            os.rmdir(path)
            print(f"Carpeta '{nombre}' eliminada con éxito (estaba vacía).")
        else:
            os.remove(path)
            print(f"Archivo '{nombre}' eliminado con éxito.")

    except Exception as e:
        print(f"ERROR al intentar eliminar: {e}")

def mostrar_informacion():
    """
    Muestra el tamaño, fecha de modificación y tipo del elemento.
    """
    nombre = input("Nombre del archivo/carpeta para ver información: ")
    path = os.path.join(os.getcwd(), nombre)

    try:
        stats = os.stat(path)

        tipo = "Carpeta" if os.path.isdir(path) else "Archivo"
        tamaño = stats.st_size
        fecha = stats.st_mtime

        fecha_mod = datetime.fromtimestamp(fecha).strftime("%d-%m-%Y %H:%M:%S")

        print("\n--- INFORMACIÓN DEL ELEMENTO ---")
        print("Nombre:", nombre)
        print("Tipo:", tipo)
        print("Tamaño:", tamaño, "bytes")
        print("Última modificación:", fecha_mod)

    except Exception as e:
        print(f"ERROR: No se pudo obtener la información: {e}")

# --- FUNCIÓN DE INICIALIZACIÓN DE DATOS DE PRUEBA ---
def crear_archivos_prueba(base_path):
    """
    Crea archivos y subcarpetas en la carpeta de ejemplo.
    """
    print("\n--- INICIALIZANDO: Cargando archivos de Rock Latino ---")

    archivos_prueba = {
        "Bandas_Esenciales.txt": "Soda Stereo, Caifanes, Aterciopelados, Fobia, Los Fabulosos Cadillacs, Enanitos Verdes.",
        "Letra_Ingrata.txt": "Ingrata...no me digas que me quieres\nNo me digas que me adoras, que me extrañas\nque ya no te creo nada...",
        "Notas_Gira_2001.txt": "Apuntes sobre el tour de Jaguares: el sonido en el D.F. estuvo mal, pero el de Guadalajara fue perfecto."
    }

    sub_carpeta = os.path.join(base_path, "Conciertos")
    try:
        os.mkdir(sub_carpeta)
        print(f"Subcarpeta '{sub_carpeta}' creada.")
    except Exception:
        pass

    archivos_creados = 0
    for nombre, contenido in archivos_prueba.items():
        path_completo = os.path.join(base_path, nombre)

        try:
            with open(path_completo, "w", encoding="utf-8") as f:
                f.write(contenido)
            archivos_creados += 1
        except Exception:
            pass

    print(f"{archivos_creados} archivos de prueba cargados con éxito.")
    print("-----------------------------------------------------")