"""
Ejercicio 6.4 - Excepciones (pág. 400)
Clase PruebaExcepciones: se ejecutan dos bloques try / except / finally y se
muestra en la ventana qué mensajes se imprimen.
  - Primer try: división por cero (ZeroDivisionError ~ ArithmeticException).
  - Segundo try: uso de un objeto nulo (AttributeError ~ NullPointerException).
"""
import tkinter as tk


class PruebaExcepciones:
    def __init__(self):
        self.mensajes = []

    def primer_try(self):
        try:
            self.mensajes.append("Ingresando al primer try")
            cociente = 10000 / 0  # Se lanza una excepción
            self.mensajes.append("Después de la división")  # nunca se ejecuta
        except ZeroDivisionError:  # Se captura la excepción
            self.mensajes.append("División por cero")
        finally:  # siempre se ejecuta
            self.mensajes.append("Ingresando al primer finally")

    def segundo_try(self):
        try:
            self.mensajes.append("Ingresando al segundo try")
            objeto = None
            objeto.to_string()  # Se lanza una excepción
            self.mensajes.append("Imprimiendo objeto")  # nunca se ejecuta
        except ZeroDivisionError:  # la excepción lanzada no es de este tipo
            self.mensajes.append("División por cero")
        except Exception:  # Se captura la excepción
            self.mensajes.append("Ocurrió una excepción")
        finally:
            self.mensajes.append("Ingresando al segundo finally")

    def ejecutar(self):
        self.mensajes = []
        self.primer_try()
        self.segundo_try()
        return self.mensajes


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prueba de excepciones")
        self.resizable(False, False)
        self.prueba = PruebaExcepciones()
        self.inicio()

    def inicio(self):
        marco = tk.Frame(self, padx=20, pady=15)
        marco.pack()
        tk.Label(marco, text="Resultado de la ejecución del programa:", anchor="w").grid(
            row=0, column=0, columnspan=2, sticky="w")
        tk.Button(marco, text="Ejecutar", width=12, command=self.ejecutar).grid(row=1, column=0, pady=8, sticky="w")
        tk.Button(marco, text="Limpiar", width=12, command=self.limpiar).grid(row=1, column=1, pady=8, sticky="w")
        self.resultado = tk.Listbox(marco, width=45, height=8)
        self.resultado.grid(row=2, column=0, columnspan=2)

    def ejecutar(self):
        self.limpiar()
        for mensaje in self.prueba.ejecutar():
            self.resultado.insert(tk.END, mensaje)

    def limpiar(self):
        self.resultado.delete(0, tk.END)


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
