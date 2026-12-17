"""
Ejercicio 6.6 - Catchs múltiples (pág. 412)
Clase CalculosNumericos con dos métodos estáticos: logaritmo neperiano y raíz
cuadrada. Si el valor no es positivo se lanza una excepción aritmética
(ArithmeticError) y si el valor no es numérico se captura ValueError
(~ InputMismatchException). Cada método tiene varios except.
"""
import math
import tkinter as tk


class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(texto):
        try:
            valor = float(texto)
            if valor <= 0:
                raise ArithmeticError("El valor debe ser un número positivo")
            return f"Resultado = {math.log(valor)}"
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular el logaritmo"
        except ValueError:
            return "El valor debe ser numérico para calcular el logaritmo"

    @staticmethod
    def calcular_raiz_cuadrada(texto):
        try:
            valor = float(texto)
            if valor < 0:
                raise ArithmeticError("El valor debe ser un número positivo")
            return f"Resultado = {math.sqrt(valor)}"
        except ArithmeticError:
            return "El valor debe ser un número positivo para calcular la raíz cuadrada"
        except ValueError:
            return "El valor debe ser numérico para calcular la raíz cuadrada"


class VentanaPrincipal(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cálculos numéricos")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        marco = tk.Frame(self, padx=20, pady=15)
        marco.pack()
        tk.Label(marco, text="Valor numérico:").grid(row=0, column=0, sticky="w")
        self.campo_valor = tk.Entry(marco, width=20)
        self.campo_valor.grid(row=0, column=1, padx=5)
        tk.Button(marco, text="Calcular", width=10, command=self.calcular).grid(row=0, column=2, padx=5)
        tk.Button(marco, text="Limpiar", width=10, command=self.limpiar).grid(row=0, column=3)

        tk.Label(marco, text="Logaritmo neperiano:", anchor="w").grid(row=1, column=0, columnspan=4, sticky="w", pady=(15, 0))
        self.logaritmo = tk.Label(marco, text="", anchor="w", fg="blue")
        self.logaritmo.grid(row=2, column=0, columnspan=4, sticky="w", padx=15)
        tk.Label(marco, text="Raíz cuadrada:", anchor="w").grid(row=3, column=0, columnspan=4, sticky="w", pady=(10, 0))
        self.raiz = tk.Label(marco, text="", anchor="w", fg="blue")
        self.raiz.grid(row=4, column=0, columnspan=4, sticky="w", padx=15)

    def calcular(self):
        texto = self.campo_valor.get().strip()
        self.logaritmo.config(text=CalculosNumericos.calcular_logaritmo_neperiano(texto))
        self.raiz.config(text=CalculosNumericos.calcular_raiz_cuadrada(texto))

    def limpiar(self):
        self.campo_valor.delete(0, tk.END)
        self.logaritmo.config(text="")
        self.raiz.config(text="")


if __name__ == "__main__":
    VentanaPrincipal().mainloop()
