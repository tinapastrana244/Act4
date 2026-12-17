"""
Ejercicio 6.5 - Lanzamiento de excepciones (pág. 406)
Clase Vendedor con nombre, apellidos y edad. El método verificar_edad lanza
(raise) una excepción ValueError (~ IllegalArgumentException) si el vendedor
es menor de 18 años o si la edad no está entre 0 y 120.
Los datos del vendedor se ingresan desde una ventana.
"""
import tkinter as tk
from tkinter import messagebox


class Vendedor:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def imprimir(self):
        return (f"Nombre del vendedor = {self.nombre}\n"
                f"Apellidos del vendedor = {self.apellidos}\n"
                f"Edad del vendedor = {self.edad}")

    def verificar_edad(self, edad):
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        if 0 <= edad < 120:
            self.edad = edad
        else:
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Vendedor")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        marco = tk.Frame(self, padx=20, pady=15)
        marco.pack()
        self.entradas = []
        for fila, texto in enumerate(("Nombre:", "Apellidos:", "Edad:")):
            tk.Label(marco, text=texto, anchor="w", width=10).grid(row=fila, column=0, pady=3)
            e = tk.Entry(marco, width=25)
            e.grid(row=fila, column=1, pady=3)
            self.entradas.append(e)
        self.campo_nombre, self.campo_apellidos, self.campo_edad = self.entradas

        botones = tk.Frame(marco)
        botones.grid(row=3, column=0, columnspan=2, pady=10)
        tk.Button(botones, text="Verificar", width=10, command=self.verificar).pack(side="left", padx=5)
        tk.Button(botones, text="Limpiar", width=10, command=self.limpiar).pack(side="left", padx=5)

        self.resultado = tk.Label(marco, text="", justify="left", anchor="w", width=38, height=3)
        self.resultado.grid(row=4, column=0, columnspan=2)

    def verificar(self):
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        if nombre == "" or apellidos == "":
            messagebox.showwarning("Alerta", "El nombre y los apellidos son obligatorios.")
            return
        try:
            edad = int(self.campo_edad.get())
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un número entero.")
            return
        vendedor = Vendedor(nombre, apellidos)
        try:
            vendedor.verificar_edad(edad)  # puede lanzar la excepción
        except ValueError as e:
            self.resultado.config(text="")
            messagebox.showerror("Excepción", str(e))
            return
        self.resultado.config(text=vendedor.imprimir())

    def limpiar(self):
        for e in self.entradas:
            e.delete(0, tk.END)
        self.resultado.config(text="")


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
