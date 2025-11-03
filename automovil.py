# Subclase Automovil: hereda de Vehiculo.
# Regla de impuesto:
#   - 8% del precio base.
#   - Si tiene 5 puertas, se RESTA 1% del precio base a ese impuesto.
# Validación: puertas > 0
# ------------------------------------------------------------

from vehiculo import Vehiculo

class Automovil(Vehiculo):
    def __init__(self, marca: str, modelo: str, precio_base: float, puertas: int):
        super().__init__(marca, modelo, precio_base)
        if puertas <= 0:
            raise ValueError("El número de puertas debe ser mayor que 0.")
        self.__puertas = int(puertas)

    @property
    def puertas(self) -> int:
        return self.__puertas

    # Implementación del método abstracto
    def impuesto(self) -> float:
        imp = self.precio_base * 0.08
        if self.__puertas == 5:
            imp -= self.precio_base * 0.01
        return imp

    # Ficha específica
    def ficha(self) -> str:
        return f"Auto {self.marca} {self.modelo} ({self.__puertas}p) - Base ${self.precio_base:,.2f}"
