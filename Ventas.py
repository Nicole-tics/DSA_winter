"""
18/12/2025

Problema: Sistema básico de ventas por vendedor

Contexto
Una empresa desea llevar el control de sus vendedores y las ventas realizadas por cada uno durante el día. 
Cada vendedor tiene múltiples ventas registradas y se necesita obtener información básica a partir de estos datos.

---

Estructura de datos esperada

Se utilizará un diccionario donde:

Clave: nombre del vendedor (string).

Valor: lista de montos de ventas (lista de números).

---

Instrucciones

1. Crea una clase llamada SistemaVentas.

2. La clase debe tener:

Un constructor que inicialice un diccionario vacío de vendedores.

Un método agregar_vendedor que reciba el nombre del vendedor y lo agregue al sistema con una lista vacía de ventas.

Un método registrar_venta que reciba el nombre del vendedor y el monto de la venta, y agregue el monto a su lista correspondiente.

Un método mostrar_ventas que muestre cada vendedor con todas sus ventas.

Un método total_vendedor que reciba el nombre de un vendedor y muestre el total de ventas realizadas (calculado manualmente).

Un método mejor_vendedor que determine y muestre el nombre del vendedor con mayor total de ventas.

3. En el programa principal:

Registra varios vendedores.

Agrega múltiples ventas a cada vendedor.

Muestra todas las ventas.

Muestra el vendedor con mayores ventas."""

class SistemaVentas:
    def __init__(self):
        self.vendedores = {}

    def agregar_vendedor(self, nombre):
        self.vendedores[nombre] = []

    def registrar_venta(self, nombre, monto):
        if nombre in self.vendedores:
            self.vendedores[nombre].append(monto)
        else:
            print(f"¡{nombre} no esta registrado!")

    def mostrar_ventas(self):
        for vendedor in self.vendedores:
            print(f"{vendedor} :{self.vendedores[vendedor]}")   

    def total_vendedor(self, nombre):            
        if nombre in self.vendedores:
            ventas = self.vendedores[nombre]
            total = 0 

            for monto in ventas:
                total += monto

            print(f"El total de ventas de {nombre} es de: {total}")
            return total
        
    def mejor_vendedor(self):
        mejor_vendedor = ""
        mayor_monto = 0

        for  nombre in self.vendedores:
            total_vendedor = self.total_vendedor(nombre)

            if total_vendedor > mayor_monto:
                mayor_monto = total_vendedor
                mejor_vendedor = nombre
        print(f"El mejor vendedor es {nombre} con un total de {mayor_monto}")           

sistemav = SistemaVentas()

# Registra varios vendedores.
sistemav.agregar_vendedor("Juan")
sistemav.agregar_vendedor("Ana")
sistemav.agregar_vendedor("Maria")

# Agrega múltiples ventas a cada vendedor.
sistemav.registrar_venta("Juan", 300)
sistemav.registrar_venta("Juan", 200)

sistemav.registrar_venta("Ana", 450)
sistemav.registrar_venta("Ana", 1000)

sistemav.registrar_venta("Maria", 555)
sistemav.registrar_venta("Maria", 600)

# Muestra todas las ventas.
sistemav.mostrar_ventas()

# Muestra el vendedor con mayores ventas.
sistemav.mejor_vendedor() 
            