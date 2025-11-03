# Clase abstracta base para Vehículo.
# Aplica encapsulamiento (atributos privados + getters),
# abstracción (método abstracto impuesto) y polimorfismo.
# ------------------------------------------------------------

from abc import ABC, abstractmethod

class Vehiculo(ABC):
    """
    Define la estructura mínima de un vehículo.
    - Atributos privados: marca, modelo, precio_base
    - Getters (solo lectura) vía @property
    - Método abstracto: impuesto()
    - Método concreto: precio_final()
    """

    def __init__(self, marca: str, modelo: str, precio_base: float):
        self.__marca = marca
        self.__modelo = modelo

        # Validación mínima: precio_base > 0
        if precio_base <= 0:
            raise ValueError("El precio base debe ser mayor que 0.")
        self.__precio_base = float(precio_base)

    # --- Getters (no hay setters; solo lectura) ---
    @property
    def marca(self) -> str:
        return self.__marca

    @property
    def modelo(self) -> str:
        return self.__modelo

    @property
    def precio_base(self) -> float:
        return self.__precio_base

    # --- Método abstracto que cada hijo debe implementar ---
    @abstractmethod
    def impuesto(self) -> float:
        """
        Debe devolver el impuesto del vehículo según su tipo.
        """
        raise NotImplementedError

    # --- Método concreto reutilizable por las hijas ---
    def precio_final(self) -> float:
        """
        Suma precio_base + impuesto (definido por cada subclase).
        """
        return self.precio_base + self.impuesto()

    # --- Salidas básicas (sobrescribibles en hijos) ---
    def ficha(self) -> str:
        return f"{self.marca} {self.modelo} - Base ${self.precio_base:,.2f}"

    def __str__(self) -> str:
        return self.ficha()
