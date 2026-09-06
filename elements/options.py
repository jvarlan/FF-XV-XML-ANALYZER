import shutil
from pathlib import Path

from elements.analyzer import analizar_xml, buscar_en_xml

def porcentaje(valor, total):
    if total == 0:
        return 0

    return (valor / total) * 100


def analyze_xml_files():

    carpeta = Path("xml")
    archivos = list(carpeta.rglob("*.xml"))

    print()
    print("Analyzing XML files...")
    print()

    if not archivos:
        print("No XML files found.")
        input("\nPress ENTER to continue...")
        return

    total_objetos = 0
    total_referencias = 0

    total_startup_true = 0
    total_startup_false = 0
    total_startup_none = 0

    tipos = {}

    archivos_validos = 0
    archivos_error = 0

    for archivo in archivos:

        resultado = analizar_xml(archivo)

        if "error" in resultado:
            archivos_error += 1
            continue

        archivos_validos += 1

        total_objetos += resultado["objetos"]
        total_referencias += resultado["referencias"]

        total_startup_true += resultado["startup_true"]
        total_startup_false += resultado["startup_false"]
        total_startup_none += resultado["startup_none"]

        for tipo, cantidad in resultado["tipos"].items():
            tipos[tipo] = tipos.get(tipo, 0) + cantidad

    print("=" * 55)
    print("                 ANALYSIS SUMMARY")
    print("=" * 55)

    total_archivos = len(archivos)

    print(
        f"Files found:       {total_archivos} "
        f"(100%)"
    )

    print(
        f"Files analyzed:    {archivos_validos} "
        f"({porcentaje(archivos_validos, total_archivos):.2f}%)"
    )

    print(
        f"Files with errors: {archivos_error} "
        f"({porcentaje(archivos_error, total_archivos):.2f}%)"
    )

    print()
    print(f"Objects:           {total_objetos}")
    print(f"References:        {total_referencias}")

    print()
    print("STARTUP LOAD")
    print("-" * 55)

    total_startup = (
        total_startup_true
        + total_startup_false
        + total_startup_none
    )

    print(
        f"TRUE:              {total_startup_true} "
        f"({porcentaje(total_startup_true, total_startup):.2f}%)"
    )

    print(
        f"FALSE:             {total_startup_false} "
        f"({porcentaje(total_startup_false, total_startup):.2f}%)"
    )

    print(
        f"NOT DEFINED:       {total_startup_none} "
        f"({porcentaje(total_startup_none, total_startup):.2f}%)"
    )

    print()
    print("OBJECT TYPES")
    print("-" * 55)

    for tipo, cantidad in sorted(
        tipos.items(),
        key=lambda x: x[1],
        reverse=True
    ):
        print(f"{tipo}: {cantidad}")

    print()
    print("=" * 55)
    print("Analysis completed.")
    print("=" * 55)

    input("\nPress ENTER to continue...")

def search_xml_files():

    carpeta = Path("xml")
    archivos = list(carpeta.rglob("*.xml"))

    if not archivos:
        print("\nNo XML files found.")
        input("\nPress ENTER to continue...")
        return

    print()

    termino = input("Search: ").strip()

    if not termino:
        return

    print()
    print("Value:")
    print("1. True")
    print("2. False")
    print("3. Both")

    opcion = input("\nSelect: ").strip()

    if opcion == "1":
        valor_bool = "true"

    elif opcion == "2":
        valor_bool = "false"

    elif opcion == "3":
        valor_bool = None

    else:
        print("\nInvalid option.")
        input("\nPress ENTER to continue...")
        return

    resultados = buscar_en_xml(archivos, termino, valor_bool)

    print()
    print("=" * 60)
    print(f"SEARCH: {termino}")
    print("=" * 60)

    if not resultados:

        print("\nNo results found.")

    else:

        for resultado in resultados:

            print()
            print(f"File: {resultado['archivo']}")
            print(f"Matches: {len(resultado['coincidencias'])}")

            for coincidencia in resultado["coincidencias"]:

                print(
                    f"    {coincidencia['elemento']}"
                    f" = {coincidencia['valor']}"
                )

    print()
    input("Press ENTER to continue...")

def search_cmdl_files():

    carpeta = Path("cmdl")
    archivos = list(carpeta.rglob("*.cmdl"))

    print()
    print("Searching .cmdl files...")
    print()

    if not archivos:
        print("No .cmdl files found.")
        input("\nPress ENTER to continue...")
        return

    archivos.sort(key=lambda p: str(p).lower())

    print("=" * 55)
    print("               CMDL FILES FOUND")
    print("=" * 55)

    for archivo in archivos:
        print(archivo.relative_to(carpeta))

    print()
    print(f"Total found: {len(archivos)}")

    salida = input("\nOutput .txt filename (leave empty to skip saving): ").strip()

    if salida:

        if not salida.lower().endswith(".txt"):
            salida += ".txt"

        with open(salida, "w", encoding="utf-8") as f:
            f.write(f"# CMDL files listing\n")
            f.write(f"# Directory searched: {carpeta.resolve()}\n")
            f.write(f"# Total found: {len(archivos)}\n")
            f.write("#" + "-" * 60 + "\n\n")

            for archivo in archivos:
                f.write(str(archivo.relative_to(carpeta)).replace("\\", "/") + "\n")

        print(f"\nListing saved to: {Path(salida).resolve()}")

    print()
    input("Press ENTER to continue...")

def export_gmdl_files():

    carpeta = Path("xml")
    archivos = list(carpeta.rglob("*.xml"))

    print()
    print("Searching for XML files containing .gmdl references...")
    print()

    if not archivos:
        print("No XML files found.")
        input("\nPress ENTER to continue...")
        return

    destino_nombre = input("Destination folder name (leave empty for 'gmdl_export'): ").strip()

    if not destino_nombre:
        destino_nombre = "gmdl_export"

    destino = Path(destino_nombre)

    encontrados = []

    for archivo in archivos:

        try:
            contenido = archivo.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        if ".gmdl" in contenido:
            encontrados.append(archivo)

    print("=" * 55)
    print("            EXPORT .gmdl XML FILES")
    print("=" * 55)

    if not encontrados:
        print("\nNo XML files with .gmdl references found.")
        input("\nPress ENTER to continue...")
        return

    for archivo in encontrados:
        print(archivo.relative_to(carpeta))

    print()
    print(f"Total found: {len(encontrados)}")

    destino.mkdir(parents=True, exist_ok=True)

    rutas_originales = []

    for archivo in encontrados:

        ruta_destino = destino / archivo.name

        if ruta_destino.exists():
            contador = 1
            while ruta_destino.exists():
                ruta_destino = destino / f"{archivo.stem}_{contador}{archivo.suffix}"
                contador += 1

        shutil.copy2(archivo, ruta_destino)

        rutas_originales.append(
            (ruta_destino.name, str(archivo.relative_to(carpeta)).replace("\\", "/"))
        )

    print(f"\nFiles copied to: {destino.resolve()}")

    salida = input("\nOutput .txt filename with original paths (leave empty to skip saving): ").strip()

    if salida:

        if not salida.lower().endswith(".txt"):
            salida += ".txt"

        ruta_txt = destino / salida

        with open(ruta_txt, "w", encoding="utf-8") as f:
            f.write(f"# Exported files original paths\n")
            f.write(f"# Source directory: {carpeta.resolve()}\n")
            f.write(f"# Total exported: {len(rutas_originales)}\n")
            f.write("#" + "-" * 60 + "\n\n")

            for nombre_copiado, ruta_original in rutas_originales:
                f.write(f"{nombre_copiado} -> {ruta_original}\n")

        print(f"\nListing saved to: {ruta_txt.resolve()}")

    print()
    input("Press ENTER to continue...")