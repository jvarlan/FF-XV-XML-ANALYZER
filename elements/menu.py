from pathlib import Path
from elements.utilities import print_color, VERDE, CIAN, limpiar_pantalla, normalizar
from elements.options import analyze_xml_files, search_xml_files, search_cmdl_files, export_gmdl_files

volver = f"[ENTER] Close aplication"
volver2 = f"..............................................."

def mostrar_menu():
    while True:
        print_color("\n======== FF XV DATA ANALYZER ==============",VERDE,"\n")
        print_color("1. Analyze XML files ",VERDE,"\n")
        print_color("2. Search in XML files ",VERDE,"\n")
        print_color("3. Search .cmdl files ",VERDE,"\n")
        print_color("4. Export XML files with .gmdl ",VERDE,"\n")
        print_color("=============================================",VERDE,"\n\n")
        print_color(volver,CIAN,"\n\n")

        opcion = input("Selecciona una opción: ")

        if not seleccionar(opcion):
            break
#opciones del menú principal  
def opcion_1():
    analyze_xml_files()
    limpiar_pantalla()
    return True

def opcion_2():
    search_xml_files()
    limpiar_pantalla()

    return True

def opcion_3():
    search_cmdl_files()
    limpiar_pantalla()

    return True

def opcion_4():
    export_gmdl_files()
    limpiar_pantalla()

    return True

    
menu = {
    "1": opcion_1,
    "2": opcion_2,
    "3": opcion_3,
    "4": opcion_4

}

def seleccionar(opcion):
    
    # si la opción escogida está en el diccionario menu, redirige a la opción escogida
    if opcion in menu:
        return menu[opcion]()
    # normaliza tanto volver como salir, y cierra el menú actual
    elif normalizar(opcion) in ("volver","salir",""):
        print_color("Cerrando aplicación...",VERDE)
        return False 
    else:
        return True