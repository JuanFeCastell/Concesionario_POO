# README — Concesionario POO (Python)

Autor: Juan Felipe Rodríguez Castellanos  


────────────────────────────────────────────────────────────────────

Tarea: Concesionario POO (Python)  
Tema: Encapsulamiento, Herencia, Abstracción y Polimorfismo.  
Módulos mínimos: vehiculo.py, automovil.py, moto.py, concesionario_main.py  

Objetivo  
Implementar un mini-sistema de concesionario aplicando correctamente los 4 pilares de la POO en Python.

────────────────────────────────────────────────────────────────────

Estructura del proyecto (entregable)

- vehiculo.py → Clase base abstracta Vehiculo (padre).  
- automovil.py → Subclase Automovil.  
- moto.py → Subclase Moto.  
- concesionario_main.py → Script principal con el menú y la ejecución.  
- table_utils.py → Utilidad para imprimir tablas en consola (no obligatoria, pero incluida).

Nota: En la consigna se pedía main.py, pero el programa principal se implementó como concesionario_main.py manteniendo la misma funcionalidad solicitada.

────────────────────────────────────────────────────────────────────

Cómo ejecutar

1. Requisitos: Python 3.8 o superior.  
2. Abre una terminal o consola en la carpeta del proyecto.  
3. Ejecuta el siguiente comando:

   python concesionario_main.py

4. En el menú interactivo puedes:
   - Agregar vehículos (auto o moto)
   - Listar el inventario
   - Consultar precio por modelo
   - Ver el total del inventario
   - Salir del sistema

────────────────────────────────────────────────────────────────────

Requerimientos funcionales (verificación)

Clase abstracta Vehiculo – vehiculo.py  
- Atributos encapsulados: _marca, _modelo, _precio_base  
  ✔ Implementados como privados y accesibles por propiedades.  
- Constructor con validación (precio_base > 0)  
  ✔ Lanza ValueError si no se cumple.  
- Propiedades de solo lectura (@property)  
  ✔ Sin setters.  
- Uso de abc.ABC y @abstractmethod para impuesto(self) -> float  
  ✔ Implementado.  
- Método precio_final(self) = precio_base + impuesto()  
  ✔ Implementado.  
- Métodos ficha() y __str__() legibles  
  ✔ Implementados correctamente.

Clase Automovil – automovil.py  
- Atributo _puertas (int)  
  ✔ Con validación: puertas > 0.  
- Método impuesto()  
  ✔ 8% del precio base; si tiene 5 puertas, resta 1% → 7%.  
- Método ficha()  
  ✔ Sobrescrito para incluir número de puertas.

Clase Moto – moto.py  
- Atributo _cc (cilindraje, int)  
  ✔ Con validación: cc > 0.  
- Método impuesto()  
  ✔ Si cc ≤ 250 → 5%; si cc > 250 → 9%.  
- Método ficha()  
  ✔ Sobrescrito para incluir cilindraje.

Script principal – concesionario_main.py  
- Lista inicial de vehículos:  
  ✔ 2 autos (uno de 5 puertas y otro de 4).  
  ✔ 2 motos (una ≤ 250cc y otra > 250cc).  
- Impresión del inventario y total  
  ✔ Usa table_utils para mostrar tablas con datos tabulados.  
- Menú interactivo  
  ✔ Permite agregar, listar, consultar y totalizar vehículos.

────────────────────────────────────────────────────────────────────

Reglas de POO aplicadas

- Encapsulamiento: ✔ Atributos con guion bajo, acceso solo mediante propiedades.  
- Herencia: ✔ Automovil y Moto heredan de Vehiculo.  
- Abstracción: ✔ Vehiculo hereda de abc.ABC y define impuesto() abstracto.  
- Polimorfismo: ✔ La lista vehiculos usa el tipo padre y llama métodos concretos según la subclase.

────────────────────────────────────────────────────────────────────

Validaciones mínimas

- precio_base > 0 → ✔ Lanza ValueError.  
- puertas > 0 → ✔ Lanza ValueError.  
- cc > 0 → ✔ Lanza ValueError.  

────────────────────────────────────────────────────────────────────

Notas de implementación

- Las tablas se imprimen con caracteres de caja usando table_utils.py.  
- No se usa base de datos; toda la información se almacena en memoria.  
- Todos los cálculos monetarios están formateados con format_money().

────────────────────────────────────────────────────────────────────

Ejemplo rápido de ejecución

Inventario inicial (semilla):

- Automóvil Volkswagen Nivus — 5 puertas (7% impuesto)  
- Automóvil Mazda 3 — 4 puertas (8% impuesto)  
- Moto Yamaha Xtz150 — 150cc (5% impuesto)  
- Moto Honda CBR600 — 600cc (9% impuesto)

Menú mostrado:

SISTEMA DEL CONCESIONARIO  
┌────────┬───────────────────────────────┐  
│Opción  │Descripción                    │  
├────────┼───────────────────────────────┤  
│1       │Agregar vehículo               │  
│2       │Listar vehículos               │  
│3       │Consultar precio por modelo    │  
│4       │Ver total del inventario       │  
│5       │Salir                          │  
└────────┴───────────────────────────────┘  

────────────────────────────────────────────────────────────────────

Créditos  
Proyecto académico desarrollado por Juan Castellanos (2025)  
para la asignatura de Programación Orientada a Objetos (POO).
