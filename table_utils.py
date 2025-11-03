# table_utils.py
# ------------------------------------------------------------
# Profe Manuel, la clase 'TableUtils.py' fue creada con el apoyo de una IA para estructurar la impresión de
# tablas y su aplicación dentro de 'ConcesionarioMain.py'.
# ------------------------------------------------------------
# Utilidades para imprimir TABLAS con caracteres de caja
# (sin dependencias externas).
# draw_table(headers, rows) -> imprime tabla bonita.
# También incluye format_money para valores monetarios.


from typing import List, Iterable, Any

def format_money(value: float) -> str:
    """Da formato de dinero: $12,345.67"""
    return f"${value:,.2f}"

def _stringify(row: Iterable[Any]) -> list[str]:
    return [("" if c is None else str(c)) for c in row]

def draw_table(headers: List[str], rows: Iterable[Iterable[Any]]) -> None:
    rows_s = [_stringify(r) for r in rows]
    headers_s = _stringify(headers)

    # Ancho de cada columna = max(header, cada celda)
    widths = [len(h) for h in headers_s]
    for r in rows_s:
        for i, cell in enumerate(r):
            if i < len(widths):
                widths[i] = max(widths[i], len(cell))
            else:
                widths.append(len(cell))

    # Constructores de líneas
    def line(left: str, mid: str, right: str, fill: str) -> str:
        parts = [fill * w for w in widths]
        return left + mid.join(parts) + right

    top    = line("┌", "┬", "┐", "─")
    sep    = line("├", "┼", "┤", "─")
    bottom = line("└", "┴", "┘", "─")

    # Imprime
    print(top)
    # Encabezados
    header_row = "│" + "│".join(h.ljust(widths[i]) for i, h in enumerate(headers_s)) + "│"
    print(header_row)
    print(sep)
    # Filas
    if rows_s:
        for r in rows_s:
            row = "│" + "│".join((r[i] if i < len(r) else "").ljust(widths[i]) for i in range(len(widths))) + "│"
            print(row)
    else:
        # Tabla vacía con un mensaje
        msg = "Sin datos"
        msg_row = "│" + msg.center(sum(widths) + len(widths) - 1) + "│"
        print(msg_row)
    print(bottom)
