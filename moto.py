# Subclase Moto: hereda de Vehiculo.
# Regla de impuesto:
#   - si cc <= 250  -> 5% del precio base
#   - si cc  > 250  -> 9% del precio base
# Validación: cc > 0
# ------------------------------------------------------------

from vehiculo import Vehiculo

class Moto(Vehiculo):
    def __init__(self, marca: str, modelo: str, precio_base: float, cc: int):
        super().__init__(marca, modelo, precio_base)
        if cc <= 0:
            raise ValueError("La cilindrada (cc) debe ser mayor que 0.")
        self.__cc = int(cc)

    @property
    def cc(self) -> int:
        return self.__cc

    # Implementación del método abstracto
    def impuesto(self) -> float:
        return self.precio_base * (0.05 if self.__cc <= 250 else 0.09)

    # Ficha específica
    def ficha(self) -> str:
        return f"Moto {self.marca} {self.modelo} ({self.__cc}cc) - Base ${self.precio_base:,.2f}"
