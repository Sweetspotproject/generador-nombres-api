from fastapi import FastAPI
import random
from typing import List

app = FastAPI()

# Este es el nuevo punto final para la URL raíz (la principal).
@app.get("/")
def inicio():
    """
    Mensaje de bienvenida y guía a la documentación.
    """
    return {
        "mensaje": "¡Hola! Bienvenido a mi API de generación de nombres.",
        "instrucciones": "Para usar la API, ve a /nombre/{cantidad_de_nombres} (ej. /nombre/3).",
        "documentacion": "Para ver la documentación interactiva, ve a /docs."
    }

nombres = [
    "Alistair", "Lyra", "Kaelen", "Seraphina", "Finnian",
    "Elara", "Talon", "Isolde", "Corbin", "Thalia"
]

@app.get("/nombre/{cantidad}", response_model=List[str])
def obtener_nombres_aleatorios(cantidad: int):
    """
    Devuelve una lista de nombres de personaje aleatorios.
    La cantidad de nombres está definida por el usuario.
    """
    if cantidad <= 0:
        return []
        
    nombres_elegidos = random.sample(nombres, min(cantidad, len(nombres)))
    
    return nombres_elegidos