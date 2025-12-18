"""
17/12/2025

Problema: Registro básico de alumnos y sus calificaciones

Contexto
Un docente necesita un sistema sencillo para registrar alumnos y almacenar varias calificaciones por alumno. Cada alumno se identifica por su nombre y tiene asociada una lista de calificaciones.

Instrucciones

1. Crea una clase llamada RegistroAlumnos.

2. La clase debe tener:

Un constructor que inicialice un diccionario vacío.

El diccionario debe usar:

Clave: nombre del alumno (string).

Valor: lista de calificaciones (lista de números).

Un método agregar_alumno que reciba el nombre del alumno y lo agregue al diccionario con una lista vacía de calificaciones.

Un método agregar_calificacion que reciba el nombre del alumno y una calificación, y la agregue a su lista correspondiente.

Un método mostrar_registro que muestre cada alumno con todas sus calificaciones.

Un método promedio_alumno que reciba el nombre de un alumno y muestre su promedio de calificaciones (calculado manualmente).

3. En el programa principal:

Agrega varios alumnos.

Registra varias calificaciones para cada alumno.

Muestra el registro completo.

Consulta el promedio de al menos un alumno."""

class RegistroAlumnos:
    def __init__(self):
        self.alumnos = {}

    def agregar_alumno(self, nombre):
        self.alumnos[nombre] = []

    def agregar_calificacion(self, nombre, cal):
        # Si el alumno existe añadir calificación
        if nombre in self.alumnos:
            self.alumnos[nombre].append(cal)
        else:
            print("{nombre} no existe!")    

    def mostrar_registro(self):
        for alumno in self.alumnos:
            print(f"{alumno} :{self.alumnos[alumno]}")

    def promedio_alumno(self, nombre):
        # Si el alumno existe imprimir promedio
        if nombre in self.alumnos:
            calificaciones = self.alumnos[nombre] 
            promedio = sum(calificaciones)/(len(calificaciones))
            print(f"{nombre}, promedio: {promedio} - {calificaciones}")
        else:
            print("{nombre} no existe!")   

TICs_3A = RegistroAlumnos()
TICs_3A.agregar_alumno("Juan")
TICs_3A.agregar_alumno("Ana")
TICs_3A.agregar_calificacion("Juan",8)
TICs_3A.agregar_calificacion("Juan",9)
TICs_3A.agregar_calificacion("Juan",10)    
TICs_3A.agregar_calificacion("Ana",5)
TICs_3A.agregar_calificacion("Ana",10)
TICs_3A.agregar_calificacion("Ana",5)
TICs_3A.agregar_calificacion("Ana",5)    
TICs_3A.mostrar_registro()
TICs_3A.promedio_alumno("Juan")
TICs_3A.promedio_alumno("Ana")            