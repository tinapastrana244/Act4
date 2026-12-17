"""
Ejercicio 6.7 - Validación de campos (pág. 418)
Clase EquipoMaratonProgramacion (nombre del equipo, universidad, lenguaje y
tamaño del equipo) formada por programadores: mínimo dos y máximo tres.
  - esta_lleno(): indica si el equipo está completo.
  - anadir(): añade un programador; si el equipo está lleno lanza una excepción.
  - validar_campo(): el nombre y los apellidos solo pueden ser texto (sin dígitos)
    y deben tener menos de 20 caracteres; si no, lanza una excepción.
"""
import tkinter as tk
from tkinter import messagebox


class Programador:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos


class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo, universidad, lenguaje_programacion):
        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion
        self.tamano_equipo = 0  # inicialmente el equipo está vacío
        self.programadores = [None] * 3  # máximo tres programadores

    def esta_lleno(self):
        return self.tamano_equipo == len(self.programadores)

    def anadir(self, programador):
        if self.esta_lleno():
            raise Exception("El equipo está completo. No se pudo agregar programador.")
        self.programadores[self.tamano_equipo] = programador
        self.tamano_equipo += 1

    @staticmethod
    def validar_campo(campo):
        if campo == "":
            raise Exception("El campo no puede estar vacío.")
        for c in campo:
            if c.isdigit():
                raise Exception("El nombre no puede tener dígitos.")
        if len(campo) >= 20:
            raise Exception("La longitud no debe ser superior a 20 caracteres.")


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Equipo maratón de programación")
        self.resizable(False, False)
        self.equipo = None
        self.inicio()

    def fila(self, marco, fila, texto):
        tk.Label(marco, text=texto, anchor="w", width=18).grid(row=fila, column=0, pady=3)
        e = tk.Entry(marco, width=25)
        e.grid(row=fila, column=1, pady=3)
        return e

    def inicio(self):
        marco = tk.Frame(self, padx=20, pady=15)
        marco.pack()
        tk.Label(marco, text="Datos del equipo", font=("Arial", 10, "bold")).grid(row=0, column=0, sticky="w")
        self.campo_equipo = self.fila(marco, 1, "Nombre del equipo:")
        self.campo_universidad = self.fila(marco, 2, "Universidad:")
        self.campo_lenguaje = self.fila(marco, 3, "Lenguaje:")
        self.boton_crear = tk.Button(marco, text="Crear equipo", width=12, command=self.crear_equipo)
        self.boton_crear.grid(row=4, column=1, sticky="e", pady=5)

        tk.Label(marco, text="Datos del integrante", font=("Arial", 10, "bold")).grid(row=5, column=0, sticky="w", pady=(10, 0))
        self.campo_nombre = self.fila(marco, 6, "Nombre:")
        self.campo_apellidos = self.fila(marco, 7, "Apellidos:")
        botones = tk.Frame(marco)
        botones.grid(row=8, column=1, sticky="e", pady=5)
        self.boton_anadir = tk.Button(botones, text="Añadir", width=10, command=self.anadir, state="disabled")
        self.boton_anadir.pack(side="left", padx=5)
        tk.Button(botones, text="Nuevo equipo", width=12, command=self.nuevo_equipo).pack(side="left")

        self.lbl_integrantes = tk.Label(marco, text="Integrantes (0/3):")
        self.lbl_integrantes.grid(row=9, column=0, sticky="w")
        self.lista = tk.Listbox(marco, width=48, height=3)
        self.lista.grid(row=10, column=0, columnspan=2)
        self.estado = tk.Label(marco, text="", fg="blue")
        self.estado.grid(row=11, column=0, columnspan=2, sticky="w", pady=(5, 0))

    def crear_equipo(self):
        nombre = self.campo_equipo.get().strip()
        universidad = self.campo_universidad.get().strip()
        lenguaje = self.campo_lenguaje.get().strip()
        if nombre == "" or universidad == "" or lenguaje == "":
            messagebox.showwarning("Alerta", "Todos los datos del equipo son obligatorios.")
            return
        self.equipo = EquipoMaratonProgramacion(nombre, universidad, lenguaje)
        for w in (self.campo_equipo, self.campo_universidad, self.campo_lenguaje, self.boton_crear):
            w.config(state="disabled")
        self.boton_anadir.config(state="normal")
        self.estado.config(text=f"Equipo {nombre} creado. Ingrese de 2 a 3 integrantes.")

    def anadir(self):
        nombre = self.campo_nombre.get().strip()
        apellidos = self.campo_apellidos.get().strip()
        try:
            EquipoMaratonProgramacion.validar_campo(nombre)
            EquipoMaratonProgramacion.validar_campo(apellidos)
            self.equipo.anadir(Programador(nombre, apellidos))
        except Exception as e:
            messagebox.showerror("Excepción", str(e))
            return
        self.lista.insert(tk.END, f"{self.equipo.tamano_equipo}. {nombre} {apellidos}")
        self.lbl_integrantes.config(text=f"Integrantes ({self.equipo.tamano_equipo}/3):")
        self.campo_nombre.delete(0, tk.END)
        self.campo_apellidos.delete(0, tk.END)
        if self.equipo.esta_lleno():
            self.estado.config(text="El equipo está completo.")
        elif self.equipo.tamano_equipo >= 2:
            self.estado.config(text="El equipo ya puede participar (mínimo 2 integrantes).")
        else:
            self.estado.config(text="Falta mínimo un integrante más.")

    def nuevo_equipo(self):
        self.equipo = None
        for w in (self.campo_equipo, self.campo_universidad, self.campo_lenguaje, self.boton_crear):
            w.config(state="normal")
        for e in (self.campo_equipo, self.campo_universidad, self.campo_lenguaje,
                  self.campo_nombre, self.campo_apellidos):
            e.delete(0, tk.END)
        self.boton_anadir.config(state="disabled")
        self.lista.delete(0, tk.END)
        self.lbl_integrantes.config(text="Integrantes (0/3):")
        self.estado.config(text="")


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
