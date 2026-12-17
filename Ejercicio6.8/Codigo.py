"""
Ejercicio 6.8 - Lectura de archivos (pág. 427)
Clase LeerArchivo: lee el archivo de texto prueba.txt usando un flujo de bytes
y muestra su contenido en la ventana. Igual que en el libro se encadenan tres
objetos:  FileIO (~ FileInputStream) -> TextIOWrapper (~ InputStreamReader)
y se lee línea por línea con readline() (~ BufferedReader.readLine()).
"""
import io
import os
import tkinter as tk
from tkinter import filedialog, messagebox


class LeerArchivo:
    def __init__(self, nombre_archivo):
        self.nombre_archivo = nombre_archivo

    def leer(self):
        lineas = []
        try:
            archivo = io.FileIO(self.nombre_archivo, "r")  # flujo de bytes
            conversor = io.TextIOWrapper(io.BufferedReader(archivo), encoding="utf-8")  # bytes -> texto
            linea = conversor.readline()
            while linea != "":
                lineas.append(linea.rstrip("\n"))
                linea = conversor.readline()  # lee la siguiente línea
            conversor.close()  # cierra el archivo
        except (OSError, UnicodeDecodeError):
            raise IOError("No se pudo leer el archivo.")
        return lineas


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Leer archivo")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        marco = tk.Frame(self, padx=20, pady=15)
        marco.pack()
        tk.Label(marco, text="Archivo:").grid(row=0, column=0, sticky="w")
        self.campo_archivo = tk.Entry(marco, width=45)
        self.campo_archivo.grid(row=0, column=1, padx=5)
        carpeta = os.path.dirname(os.path.abspath(__file__))
        self.campo_archivo.insert(0, os.path.join(carpeta, "prueba.txt"))
        tk.Button(marco, text="Examinar...", width=10, command=self.examinar).grid(row=0, column=2)

        botones = tk.Frame(marco)
        botones.grid(row=1, column=1, sticky="w", padx=5, pady=8)
        tk.Button(botones, text="Leer", width=10, command=self.leer).pack(side="left", padx=(0, 5))
        tk.Button(botones, text="Limpiar", width=10, command=self.limpiar).pack(side="left")

        self.contenido = tk.Text(marco, width=72, height=10, wrap="none", state="disabled")
        self.contenido.grid(row=2, column=0, columnspan=3)

    def examinar(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt"), ("Todos", "*.*")])
        if ruta:
            self.campo_archivo.delete(0, tk.END)
            self.campo_archivo.insert(0, ruta)

    def leer(self):
        try:
            lineas = LeerArchivo(self.campo_archivo.get().strip()).leer()
        except IOError as e:
            messagebox.showerror("Error", str(e))
            return
        self.contenido.config(state="normal")
        self.contenido.delete("1.0", tk.END)
        for linea in lineas:
            self.contenido.insert(tk.END, linea + "\n")
        self.contenido.config(state="disabled")

    def limpiar(self):
        self.contenido.config(state="normal")
        self.contenido.delete("1.0", tk.END)
        self.contenido.config(state="disabled")


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
