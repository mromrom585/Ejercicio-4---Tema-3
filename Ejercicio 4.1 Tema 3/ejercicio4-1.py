import os
print("📂 Carpeta actual:", os.getcwd())
print("📄 Archivos en esta carpeta:", os.listdir())

import pygame
from time import sleep

# Inicializar pygame para sonidos
pygame.mixer.init()

# Cargar los sonidos
pygame.mixer.music.load("bg_music.mp3")  # Música de fondo
sonido_disparo = pygame.mixer.Sound("shoot.mp3")  # Efecto de disparo

# Reproducir música en bucle
pygame.mixer.music.play(-1)

class Barco:
    def __init__(self, nombre, posicionX, posicionY, velocidad, rumbo, numeroMunicion):
        self.nombre = nombre
        self.posicionX = posicionX
        self.posicionY = posicionY
        self.velocidad = velocidad
        self.rumbo = rumbo
        self.numeroMunicion = numeroMunicion

    def __str__(self):
        return (f"Barco: {self.nombre}\n"
                f"Posición: ({self.posicionX}, {self.posicionY})\n"
                f"Velocidad: {self.velocidad} km/h\n"
                f"Rumbo: {self.rumbo}°\n"
                f"Munición: {self.numeroMunicion}\n")

    def disparar(self):
        if self.numeroMunicion > 0:
            print(f"{self.nombre} ha disparado 💥")
            self.numeroMunicion -= 1
            sonido_disparo.play()
        else:
            print(f"{self.nombre} no tiene munición 😢")

    def setVelocidad(self, nuevaVelocidad):
        if 0 <= nuevaVelocidad <= 20:
            self.velocidad = nuevaVelocidad
            print(f"{self.nombre} ahora navega a {self.velocidad} km/h")
        else:
            print("Error: la velocidad debe estar entre 0 y 20 km/h.")

    def setRumbo(self, nuevoRumbo):
        if 1 <= nuevoRumbo <= 359:
            self.rumbo = nuevoRumbo
            print(f"{self.nombre} ahora tiene rumbo {self.rumbo}°")
        else:
            print("Error: el rumbo debe estar entre 1 y 359 grados.")


# Crear 3 barcos
barco1 = Barco("Titanic", 10, 20, 15, 90, 5)
barco2 = Barco("Poseidón", 0, 0, 10, 180, 3)
barco3 = Barco("Nautilus", 50, 75, 8, 270, 2)

# Probar los métodos
for barco in [barco1, barco2, barco3]:
    print("Antes de las acciones:")
    print(barco)

    barco.disparar()
    barco.setVelocidad(18)
    barco.setRumbo(120)

    print("Después de las acciones:")
    print(barco)
    print("-" * 40)
    sleep(2)

# Al terminar, detener música
pygame.mixer.music.stop()