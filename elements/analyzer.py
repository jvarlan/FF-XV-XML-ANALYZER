import xml.etree.ElementTree as ET


def analizar_xml(archivo):
    try:
        arbol = ET.parse(archivo)
        raiz = arbol.getroot()

    except ET.ParseError as error:
        return {
            "archivo": str(archivo),
            "error": str(error)
        }

    objetos = raiz.findall(".//object")
    referencias = raiz.findall(".//reference")

    startup_true = 0
    startup_false = 0
    startup_none = 0

    tipos = {}

    for objeto in objetos:

        tipo = objeto.get("type", "Unknown")

        tipos[tipo] = tipos.get(tipo, 0) + 1

        startup = objeto.find("startupLoad_")

        if startup is None:
            startup_none += 1

        elif startup.text and startup.text.strip().lower() == "true":
            startup_true += 1

        elif startup.text and startup.text.strip().lower() == "false":
            startup_false += 1

    return {
        "archivo": str(archivo),
        "objetos": len(objetos),
        "referencias": len(referencias),
        "startup_true": startup_true,
        "startup_false": startup_false,
        "startup_none": startup_none,
        "tipos": tipos
    }


def buscar_en_xml(archivos, termino, valor_bool=None):

    termino = termino.lower().strip()

    resultados = []

    for archivo in archivos:

        try:
            arbol = ET.parse(archivo)
            raiz = arbol.getroot()

        except ET.ParseError:
            continue

        coincidencias = []

        for elemento in raiz.iter():

            # Buscar en nombre de etiqueta
            if termino in elemento.tag.lower():

                valor = elemento.text.strip() if elemento.text else ""

                # Filtrar True / False
                if valor_bool is not None:

                    if valor.lower() != valor_bool:
                        continue

                coincidencias.append({
                    "elemento": elemento.tag,
                    "valor": valor
                })

        if coincidencias:

            resultados.append({
                "archivo": str(archivo),
                "coincidencias": coincidencias
            })

    return resultados