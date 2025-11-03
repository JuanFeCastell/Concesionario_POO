# concesionario_main.py
# ------------------------------------------------------------
# Menú interactivo por consola para:
#   1) Agregar vehículos (auto o moto) con input()
#   2) Listar vehículos en una tabla
#   3) Consultar precio final por modelo (tabla)
#   4) Ver total del inventario (tabla)
# Todo se presenta en tablas (table_utils).
# Mantiene además 4 vehículos iniciales "semilla".
# ------------------------------------------------------------

from automovil import Automovil
from moto import Moto
from table_utils import draw_table, format_money

# ----------------------- Datos iniciales -----------------------
# Se mantienen estos 4 vehículos para reproducir los resultados base.
vehiculos = [
    Automovil("Volkswagen",   "Nivus", 15000, 5),   # 8% - 1% = 7%  -> impuesto 1050
    Automovil("Mazda",    "3",       18000, 4),   # 8%            -> impuesto 1440
    Moto("Yamaha",        "Xtz150",      9000, 150),  # 5%            -> impuesto 450
    Moto("Honda",      "CBR600",    12000, 600), # 9%            -> impuesto 1080
]

# ----------------------- Helpers de entrada -----------------------
def _input_float(msg: str) -> float:
    while True:
        try:
            return float(input(msg).strip().replace(",", ""))
        except ValueError:
            print("Ingrese un número válido (use solo dígitos y punto).")

def _input_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Ingrese un entero válido.")

def _input_tipo() -> str:
    while True:
        t = input("¿Qué deseas agregar? (auto/moto): ").strip().lower()
        t = t.replace("á", "a").replace("ó", "o")
        if t in ("auto", "automovil", "moto"):
            return "auto" if t != "moto" else "moto"
        print("Opción inválida. Escriba 'auto' o 'moto'.")

# ----------------------- Acciones del menú -----------------------
def agregar_vehiculo():
    tipo = _input_tipo()
    marca = input("Marca: ").strip()
    modelo = input("Modelo: ").strip()
    precio = _input_float("Precio base: ")

    try:
        if tipo == "auto":
            puertas = _input_int("Número de puertas: ")
            v = Automovil(marca, modelo, precio, puertas)
            vehiculos.append(v)
            headers = ["Resultado", "Tipo", "Marca", "Modelo", "Puertas", "Precio Base", "Impuesto", "Precio Final"]
            rows = [[
                "Vehículo agregado",
                "Auto",
                v.marca,
                v.modelo,
                puertas,
                format_money(v.precio_base),
                format_money(v.impuesto()),
                format_money(v.precio_final()),
            ]]
            draw_table(headers, rows)
        else:
            cc = _input_int("Cilindraje (cc): ")
            v = Moto(marca, modelo, precio, cc)
            vehiculos.append(v)
            headers = ["Resultado", "Tipo", "Marca", "Modelo", "CC", "Precio Base", "Impuesto", "Precio Final"]
            rows = [[
                "Vehículo agregado",
                "Moto",
                v.marca,
                v.modelo,
                f"{cc}",
                format_money(v.precio_base),
                format_money(v.impuesto()),
                format_money(v.precio_final()),
            ]]
            draw_table(headers, rows)
    except ValueError as e:
        draw_table(["Error"], [[str(e)]])

def listar_vehiculos():
    headers = ["#", "Tipo", "Marca", "Modelo", "Extra", "Precio Base", "Impuesto", "Precio Final"]
    rows = []
    for i, v in enumerate(vehiculos, start=1):
        if isinstance(v, Automovil):
            tipo = "Auto"
            extra = f"{v.puertas} puertas"
        else:
            tipo = "Moto"
            extra = f"{v.cc} cc"

        rows.append([
            i, tipo, v.marca, v.modelo, extra,
            format_money(v.precio_base),
            format_money(v.impuesto()),
            format_money(v.precio_final()),
        ])
    draw_table(headers, rows)

def consultar_precio():
    modelo = input("Modelo a consultar (coincidencia exacta): ").strip().lower()
    encontrados = [v for v in vehiculos if v.modelo.lower() == modelo]

    if not encontrados:
        draw_table(["Resultado"], [["No se encontró un vehículo con ese modelo."]])
        return

    # Mostramos todos los que coincidan con el modelo (por si hay más de uno)
    headers = ["Tipo", "Marca", "Modelo", "Extra", "Precio Base", "Impuesto", "Precio Final"]
    rows = []
    for v in encontrados:
        if isinstance(v, Automovil):
            extra = f"{v.puertas} puertas"
            tipo = "Auto"
        else:
            extra = f"{v.cc} cc"
            tipo = "Moto"
        rows.append([
            tipo, v.marca, v.modelo, extra,
            format_money(v.precio_base),
            format_money(v.impuesto()),
            format_money(v.precio_final())
        ])
    draw_table(headers, rows)

def total_inventario():
    total = sum(v.precio_final() for v in vehiculos)
    draw_table(["TOTAL DEL INVENTARIO"], [[format_money(total)]])

def mostrar_menu():
    headers = ["Opción", "Descripción"]
    rows = [
        ["1", "Agregar vehículo"],
        ["2", "Listar vehículos"],
        ["3", "Consultar precio por modelo"],
        ["4", "Ver total del inventario"],
        ["5", "Salir"],
    ]
    draw_table(headers, rows)

# ----------------------- Programa principal -----------------------
def main():
    while True:
        print("\nSISTEMA DEL CONCESIONARIO")
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if   opcion == "1": agregar_vehiculo()
        elif opcion == "2": listar_vehiculos()
        elif opcion == "3": consultar_precio()
        elif opcion == "4": total_inventario()
        elif opcion == "5":
            draw_table(["Mensaje"], [["¡Gracias por usar el sistema!"]])
            break
        else:
            draw_table(["Error"], [["Opción no válida. Intente de nuevo."]])

if __name__ == "__main__":
    main()
