"""
16/12/2025

Problema: Control básico de una cuenta bancaria

Contexto
Un banco necesita un programa sencillo para representar cuentas bancarias de sus clientes. Cada cuenta debe almacenar información básica y permitir realizar operaciones simples.

Instrucciones
1. Crea una clase llamada CuentaBancaria.

2. La clase debe tener:

Un constructor que reciba el nombre del titular y el saldo inicial.

Un método llamado mostrar_info que imprima el nombre del titular y el saldo actual.

Un método llamado depositar que reciba una cantidad y la sume al saldo.

Un método llamado retirar que reciba una cantidad y reste el monto del saldo solo si hay saldo suficiente.


3. En el programa principal:

Crea al menos dos objetos de la clase CuentaBancaria.

Realiza depósitos y retiros en cada cuenta.

Muestra la información final de cada cuenta usando mostrar_info."""

class CuentaBancaria:
    def __init__(self, nombre_titular,saldo_inicial):
        self.nombre_titular = nombre_titular
        self.saldo_inicial = saldo_inicial

    def mostrar_info(self):
        print(f"{self.nombre_titular} su saldo inicial es de ${self.saldo_inicial}")  

    def depositar(self, cantidad):
        self.saldo_inicial = self.saldo_inicial + cantidad # actualizamos saldo
        print(f"Deposito de {cantidad}")                  
        print(f"Su saldo ahora es de {self.saldo_inicial}")  

    def retirar(self, cantidad):
        if self.saldo_inicial < cantidad:
            print("¡SALDO INSUFICIENTE!")

        else:
            self.saldo_inicial = self.saldo_inicial - cantidad
            print("¡RETIRO EXITOSO!")

Cliente1 = CuentaBancaria("Maria", 20000)
Cliente1.mostrar_info()
Cliente1.depositar(1000)
Cliente1.retirar(40000)

print("++++++++++++++++++++++++++++++++++++++++++++")

Cliente2 = CuentaBancaria("Luis", 30000)
Cliente2.mostrar_info()
Cliente2.depositar(10000)
Cliente2.retirar(1000)