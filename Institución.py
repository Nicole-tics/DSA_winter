""" 
15/12/2025

Contexto
Una institución desea representar personas dentro de un sistema sencillo. De cada persona se necesita almacenar su nombre y su edad, así como realizar algunas acciones básicas relacionadas con esta información.
Instrucciones
Crea una clase llamada Persona.
La clase debe contar con:
Un constructor que reciba el nombre y la edad de la persona.
Un método llamado saludar que muestre en pantalla un mensaje con el nombre y la edad de la persona.
Un método llamado es_mayor_de_edad que regrese True si la persona tiene 18 años o más, y False en caso contrario.
En el programa principal:
Crea al menos dos objetos de la clase Persona con diferentes valores.
Llama al método saludar para cada objeto.
Muestra en pantalla el resultado del método es_mayor_de_edad para cada persona."""

class Persona: # El nombre de la clase siempre se inicia con mayúsculas.
    # Constructor
    def __init__(self, nombre, edad): # <---constructor __init__ # Sin importar que estructura sea siempre se usa el self.
        self.nombre = nombre            # el self contiene todo lo que construí en el construtor.
        self.edad = edad

    # Método    
    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años") # {} son para formatear la cadena.


    # Método
    def es_mayor_de_edad(self):
        return self.edad >= 18 # es una condición y solo nos dira si es cierto o no que es mayor de edad


Persona1 = Persona ("Juan Lopez", 28) 
Persona2 = Persona ("Luis Rivas", 15)  

Persona1.saludar()  # se usan () para acceder a un método de la clase. 
Persona2.saludar()  # si solo quiero jalar el valor de un método de la clase no lleva

print (Persona1.es_mayor_de_edad()) # True
print (Persona2.es_mayor_de_edad()) # False