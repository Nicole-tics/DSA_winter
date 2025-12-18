"""
16/12/2025

Problema: Gestión básica de calificaciones de un grupo

Contexto
Un docente necesita un programa sencillo para registrar y consultar las calificaciones de un grupo de estudiantes. 
Cada grupo tendrá una lista de calificaciones y se deberán realizar operaciones básicas sobre dicha lista.

Instrucciones

1. Crea una clase llamada Grupo.

2. La clase debe tener:

Un constructor que reciba el nombre del grupo.

Un atributo que almacene las calificaciones en una lista.

Un método llamado agregar_calificacion que reciba una calificación y la agregue a la lista.

Un método llamado mostrar_calificaciones que imprima todas las calificaciones junto con su posición (índice) en la lista.

Un método llamado obtener_calificacion que reciba un índice y muestre la calificación correspondiente a esa posición.

3. En el programa principal:

Crea al menos un objeto de la clase Grupo.

Agrega varias calificaciones.

Consulta calificaciones usando distintos índices."""

class Grupo:
    def __init__(self,nombre_grupo):
        self.nombre_grupo = nombre_grupo
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion) 

    def mostrar_calificaciones (self):
        no_elementos = len(self.calificaciones)
        for elemento in range (no_elementos):
            print(f"{elemento + 1} {self.calificaciones [elemento]}") # Elemento es el valor númerico que recorre

    def obtener_calificacion(self, indice):
        print(f"Indice {indice} calificación: {self.calificaciones [indice - 1]}")

grupo1 = Grupo("TIC´s 3A")
grupo1.agregar_calificacion(8)
grupo1.agregar_calificacion(10)
grupo1.agregar_calificacion(7)
grupo1.agregar_calificacion(6)
grupo1.mostrar_calificaciones()
indice = int (input("Ingrese el valor del indice")) # Input es para que l usuario pueda ingresar texto 
                                                    #Como es una cadena de texto se castea: int(input("ingresar valores"))
grupo1.obtener_calificacion(2)