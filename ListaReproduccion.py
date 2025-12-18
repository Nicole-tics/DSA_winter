"""
16/12/2025

Problema: Gestión básica de una lista de reproducción

Contexto
Una aplicación de música necesita representar listas de reproducción sencillas. Cada lista debe almacenar información básica y permitir realizar acciones elementales sobre ella.

Instrucciones

1. Crea una clase llamada ListaReproduccion.

2. La clase debe tener:

Un constructor que reciba el nombre de la lista.

Un atributo que almacene las canciones (puede ser una lista).

Un método llamado agregar_cancion que reciba el nombre de una canción y la agregue a la lista.

Un método llamado mostrar_canciones que imprima todas las canciones de la lista.

3. En el programa principal:

Crea al menos dos objetos de la clase ListaReproduccion.

Agrega canciones a cada lista.

Muestra las canciones de cada lista usando mostrar_canciones"""
class ListaReproduccion:
    def __init__(self,nombre_lista):
        self.nombre_lista = nombre_lista
        self.canciones = [] # Aquí se guardan las canciones

    def agregar_cancion(self,nombre_cancion):
        self.canciones.append(nombre_cancion)# la lista canciones que es atrubuto de la instancia agrega a la ista
        print(f"Se agrego {nombre_cancion} a la lista {self.nombre_lista}")    

    def mostrar_canciones(self):
        elementos = len(self.canciones) #elementos dice cuantas canciones hay, el range es un iterador
        for elemento in range (elementos): # en el range se inicia con 0. Ejemplo: 0,1,2 
            print(f"{elemento + 1} {self.canciones [elemento]}") 

lista1 = ListaReproduccion("Morat")
lista1.agregar_cancion("Antes de los veinte")
lista1.agregar_cancion("Mi suerte")
lista1.agregar_cancion("Mi nuevo vicio")
lista1.mostrar_canciones()