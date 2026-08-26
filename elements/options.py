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

    resultados = buscar_en_xml(archivos, termino)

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

    resultados = buscar_en_xml(archivos, termino)

    print()
    print("=" * 60)
    print(f"SEARCH RESULTS: {len(resultados)}")
    print("=" * 60)

    if not resultados:
        print("\nNo results found.")

    else:

        for resultado in resultados:

            print()
            print(f"File:  {resultado['archivo']}")
            print(f"Index: {resultado['objectIndex']}")
            print(f"Name:  {resultado['nombre']}")
            print(f"Type:  {resultado['tipo']}")
            print(f"Path:  {resultado['path']}")

    print()
    input("Press ENTER to continue...")