import tkinter as tk
from tkinter import ttk, messagebox
import math
import pygame
import random
import os

# Inicializamos pygame para el sonido
pygame.mixer.init()
pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.play(-1)

# ---------------- Clase Barco ----------------
class Barco:
    def __init__(self, canvas, nombre, x, y):
        self.canvas = canvas
        self.nombre = nombre
        self.x = x
        self.y = y
        self.velocidad = random.randint(5, 15)
        self.rumbo = random.randint(0, 359)
        self.municion = random.randint(3, 6)

        # Cargar imagen PNG del barco
        ruta_imagen = os.path.join(os.path.dirname(__file__), "barco.png")
        self.imagen = tk.PhotoImage(file=ruta_imagen)
        self.icono = self.canvas.create_image(self.x, self.y, image=self.imagen)

    def mover(self):
        rad = math.radians(self.rumbo)
        self.x += self.velocidad * math.cos(rad) * 0.2  # 0.2 = suaviza el movimiento
        self.y -= self.velocidad * math.sin(rad) * 0.2
        self.canvas.coords(self.icono, self.x, self.y)

        # Rebote en los bordes del canvas
        if self.x < 20 or self.x > 780:
            self.rumbo = (180 - self.rumbo) % 360
        if self.y < 20 or self.y > 580:
            self.rumbo = (-self.rumbo) % 360

    def disparar(self):
        if self.municion > 0:
            self.municion -= 1
            pygame.mixer.Sound("shoot.mp3").play()
            print(f"{self.nombre} ha disparado 💥 ({self.municion} municiones restantes)")
        else:
            messagebox.showinfo("Sin munición", f"{self.nombre} no tiene munición disponible.")

    def __str__(self):
        return f"{self.nombre} (Vel: {self.velocidad} | Rumbo: {self.rumbo}° | Mun: {self.municion})"


# ---------------- Clase Juego ----------------
class JuegoBarcos:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Barcos 🛳️")
        self.root.geometry("1000x700")

        # Canvas
        self.canvas = tk.Canvas(root, width=800, height=600, bg="lightblue")
        self.canvas.pack(side="left", fill="both", expand=True)

        # Panel lateral
        panel = tk.Frame(root, bg="#f0f0f0", width=200)
        panel.pack(side="right", fill="y")

        tk.Label(panel, text="Control de barcos", bg="#f0f0f0", font=("Arial", 12, "bold")).pack(pady=10)

        # Selector de barcos
        self.selector = ttk.Combobox(panel, state="readonly")
        self.selector.pack(pady=5)
        self.selector.bind("<<ComboboxSelected>>", self.seleccionar_barco)

        # Botones
        ttk.Button(panel, text="Nuevo barco", command=self.nuevo_barco).pack(pady=5)
        ttk.Button(panel, text="Disparar", command=self.disparar_barco).pack(pady=5)
        ttk.Button(panel, text="Cambiar velocidad", command=self.cambiar_velocidad).pack(pady=5)
        ttk.Button(panel, text="Cambiar rumbo", command=self.cambiar_rumbo).pack(pady=5)

        self.info = tk.Label(panel, text="Selecciona un barco", bg="#f0f0f0", justify="left", wraplength=180)
        self.info.pack(pady=10)

        # Lista de barcos
        self.barcos = []
        self.barco_activo = None

        # Bucle de movimiento
        self.actualizar_movimiento()

    def nuevo_barco(self):
        nombre = f"Barco{len(self.barcos) + 1}"
        x, y = random.randint(100, 700), random.randint(100, 500)
        barco = Barco(self.canvas, nombre, x, y)
        self.barcos.append(barco)
        self.actualizar_selector()
        self.selector.set(nombre)
        self.barco_activo = barco
        self.info.config(text=str(barco))

    def actualizar_selector(self):
        self.selector["values"] = [b.nombre for b in self.barcos]

    def seleccionar_barco(self, event):
        nombre = self.selector.get()
        for b in self.barcos:
            if b.nombre == nombre:
                self.barco_activo = b
                self.info.config(text=str(b))
                break

    def disparar_barco(self):
        if self.barco_activo:
            self.barco_activo.disparar()
            self.info.config(text=str(self.barco_activo))

    def cambiar_velocidad(self):
        if self.barco_activo:
            nueva = random.randint(1, 20)
            self.barco_activo.velocidad = nueva
            self.info.config(text=f"{self.barco_activo.nombre} → Velocidad: {nueva}")

    def cambiar_rumbo(self):
        if self.barco_activo:
            nuevo = random.randint(0, 359)
            self.barco_activo.rumbo = nuevo
            self.info.config(text=f"{self.barco_activo.nombre} → Rumbo: {nuevo}°")

    def actualizar_movimiento(self):
        for barco in self.barcos:
            barco.mover()
        self.root.after(50, self.actualizar_movimiento)  # actualiza cada 50ms


# ---------------- Ejecutar programa ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoBarcos(root)
    root.mainloop()