from fastapi import FastAPI
import random

# Crea una instancia de FastAPI. Esto es el "corazón" de tu API.
app = FastAPI()

# Una lista de nombres de fantasía para nuestro generador.
nombres = [
    "Alistair", "Lyra", "Kaelen", "Seraphina", "Finnian",
    "Elara", "Talon", "Isolde", "Corbin", "Thalia"
]

# Define un "punto final" de la API. Cuando alguien visite la URL /nombre,
# se ejecutará la función que está debajo.
@app.get("/nombre")
def obtener_nombre_aleatorio():
    """
    Devuelve un nombre de personaje aleatorio de la lista.
    """
    # Usa la función `random.choice` de Python para seleccionar un nombre.
    nombre_elegido = random.choice(nombres)
    
    # Retorna el nombre en formato de diccionario, lo que se convertirá en JSON.
    return {"nombre": nombre_elegido}