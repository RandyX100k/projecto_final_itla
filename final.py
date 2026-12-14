
import random
import unicodedata

FILAS = 5
COLUMNAS = 6
LETRAS = "ABCDE"
LIBRE = "."
OCUPADO = "X"

DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

def normalizar(texto):
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto.replace(" ", "")


def crear_asientos():
    return [[None for _ in range(COLUMNAS)] for _ in range(FILAS)]


def crear_reservas():
   
    reservas = {}
    for dia, funciones in cartelera.items():
        for f in funciones:
            asientos = crear_asientos()
            for _ in range(random.randint(3, 10)):
                asientos[random.randrange(FILAS)][random.randrange(COLUMNAS)] = "Cliente"
            reservas[(dia, f["sala"])] = asientos
    return reservas


reservas = crear_reservas()


def buscar_dia(texto):
    for dia in DIAS:
        if normalizar(dia) == normalizar(texto):
            return dia
    return None


def buscar_funcion(dia, sala, horario):
    for f in cartelera[dia]:
        if f["sala"] == sala and normalizar(f["horario"]) == normalizar(horario):
            return f
    return None


def parsear_asiento(texto):
    texto = texto.strip().upper()
    if len(texto) < 2 or texto[0] not in LETRAS or not texto[1:].isdigit():
        return None
    fila = LETRAS.index(texto[0])
    col = int(texto[1:]) - 1
    if not (0 <= col < COLUMNAS):
        return None
    return fila, col



def pedir_dia():
    dia = buscar_dia(input("Día (Lunes a Domingo): "))
    if dia is None:
        print("✗ Día inválido.")
    return dia


def pedir_funcion():
    """Pide día, sala y horario. Devuelve (dia, funcion) o None."""
    dia = pedir_dia()
    if dia is None:
        return None

    sala_txt = input("Sala (1-5): ").strip()
    if not sala_txt.isdigit():
        print("✗ La sala debe ser un número.")
        return None

    horario = input("Horario (ej. 4:30 pm): ")
    funcion = buscar_funcion(dia, int(sala_txt), horario)
    if funcion is None:
        print(f"✗ La sala {sala_txt} no tiene función a las {horario.strip()} el {dia}.")
        return None
    return dia, funcion


def pedir_asiento():
    asiento = parsear_asiento(input(f"Asiento (ej. C3, filas A-{LETRAS[-1]}, columnas 1-{COLUMNAS}): "))
    if asiento is None:
        print("✗ El asiento no existe dentro del rango de la sala.")
    return asiento



def mostrar_cartelera_dia(dia):
    print(f"\n--- Cartelera del {dia} ---")
    print(f"{'Película':<40}{'Sala':<6}{'Horario':<10}{'Formato'}")
    print("-" * 66)
    for f in sorted(cartelera[dia], key=lambda x: x["sala"]):
        print(f"{f['pelicula']:<40}{f['sala']:<6}{f['horario']:<10}{f['formato']}")


def ver_cartelera():
    dia = pedir_dia()
    if dia:
        mostrar_cartelera_dia(dia)


def imprimir_asientos(dia, funcion):
    asientos = reservas[(dia, funcion["sala"])]
    print(f"\n{funcion['pelicula']} | {dia} {funcion['horario']} | "
          f"Sala {funcion['sala']} | {funcion['formato']}")
    print(f"({LIBRE} = libre, {OCUPADO} = ocupado)\n")
    print("     " + "  ".join(str(c + 1) for c in range(COLUMNAS)))
    print("   " + "---" * COLUMNAS + "-")
    for i, fila in enumerate(asientos):
        simbolos = "  ".join(LIBRE if a is None else OCUPADO for a in fila)
        print(f" {LETRAS[i]} |  {simbolos}")
    print("\n          [ PANTALLA ]")


def mostrar_asientos():
    datos = pedir_funcion()
    if datos:
        imprimir_asientos(*datos)


def reservar():
    datos = pedir_funcion()
    if not datos:
        return
    dia, funcion = datos
    imprimir_asientos(dia, funcion)

    asiento = pedir_asiento()
    if not asiento:
        return
    fila, col = asiento
    asientos = reservas[(dia, funcion["sala"])]

    if asientos[fila][col] is not None:
        print("✗ Ese asiento ya está ocupado.")
        return

    nombre = input("Nombre de quien reserva: ").strip() or "Cliente"
    asientos[fila][col] = nombre
    print(f"\n✓ Reserva confirmada para {nombre}: asiento {LETRAS[fila]}{col + 1}")
    print(f"  {funcion['pelicula']} | {dia} {funcion['horario']} | "
          f"Sala {funcion['sala']} | {funcion['formato']}")


def cancelar():
    datos = pedir_funcion()
    if not datos:
        return
    dia, funcion = datos

    asiento = pedir_asiento()
    if not asiento:
        return
    fila, col = asiento
    asientos = reservas[(dia, funcion["sala"])]

    if asientos[fila][col] is None:
        print("✗ Ese asiento no está reservado, no hay nada que cancelar.")
        return

    nombre = asientos[fila][col]
    asientos[fila][col] = None
    print(f"Reservas de {nombre} cancelada. Asiento {LETRAS[fila]}{col + 1} liberado.")


def contar(dia, sala):
    asientos = reservas[(dia, sala)]
    ocupados = sum(1 for fila in asientos for a in fila if a is not None)
    total = FILAS * COLUMNAS
    return total - ocupados, ocupados, total


def ver_disponibilidad():
    dia = pedir_dia()
    if not dia:
        return
    print(f"\n--- Disponibilidad del {dia} ---")
    print(f"{'Película':<40}{'Sala':<6}{'Horario':<10}{'Libres':<8}{'Ocup.':<7}{'Ocup. %'}")
    print("-" * 79)
    for f in sorted(cartelera[dia], key=lambda x: x["sala"]):
        libres, ocupados, total = contar(dia, f["sala"])
        pct = ocupados / total * 100
        print(f"{f['pelicula']:<40}{f['sala']:<6}{f['horario']:<10}"
              f"{libres:<8}{ocupados:<7}{pct:.0f}%")


def menu():
    print("\n===== CineMax - Sistema de Reservas =====")
    print("1. Ver cartelera de un día")
    print("2. Mostrar asientos de una función")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")
    return input("Seleccione una opción: ").strip()


def main():
    acciones = {
        "1": ver_cartelera,
        "2": mostrar_asientos,
        "3": reservar,
        "4": cancelar,
        "5": ver_disponibilidad,
    }
    while True:
        opcion = menu()
        if opcion == "6":
            print("¡Gracias por usar CineMax! Hasta pronto.")
            break
        accion = acciones.get(opcion)
        if accion:
            accion()
        else:
            print("✗ Opción inválida, intente de nuevo.")


main()