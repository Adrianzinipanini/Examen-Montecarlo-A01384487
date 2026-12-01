import numpy as np
import pandas as pd
from abc import ABC, abstractmethod


class Funcion(ABC):
    @abstractmethod
    def evaluar(self, x):
        pass
    @abstractmethod
    def integral_exacta(self, a, b):
        pass


class Polinomial(Funcion):
    
    def __init__(self, coeficientes):
        self.coeficientes = coeficientes

    def evaluar(self, x):
        return sum(
            coef * x ** i
            for i, coef in enumerate(self.coeficientes)
        )

    def integral_exacta(self, a, b):
        return sum(
            coef / (i + 1) * (b ** (i + 1) - a ** (i + 1))
            for i, coef in enumerate(self.coeficientes)
        )


class Trigonometrica(Funcion):
    
    def __init__(self, a1, b1, a2, b2):
        self.a1 = a1
        self.b1 = b1
        self.a2 = a2
        self.b2 = b2

    def evaluar(self, x):
        return (self.a1 * np.sin(self.b1 * x) + self.a2 * np.cos(self.b2 * x))

    def integral_exacta(self, a, b):

        seno = 0 
        coseno = self.a2 * (b-a)

        if self.b1 != 0:
            seno = self.a1 / self.b1 * (np.cos(self.b1 * a) - np.cos(self.b1 * b))
        if self.b2 != 0:
            coseno = self.a2 / self.b2 * (np.sin(self.b2 * b) - np.sin(self.b2 * a))

        return seno + coseno


class Exponencial(Funcion):

    def __init__(self, a, b):
        if b <= 0:
            raise ValueError("La base debe ser positiva")

        self.a = a
        self.b = b

    def evaluar(self, x):
        return self.a * self.b ** x

    def integral_exacta(self, a, b):
        if self.b == 1:
            return self.a * (b - a)

        return self.a * (self.b ** b - self.b ** a) / np.log(self.b)


class MonteCarlo:

    def __init__(self, funcion, a, b, n, semilla=None):

        if a >= b:
            raise ValueError("Intervalo invalido")

        if n < 1:
            raise ValueError("Numero de replicas invalido")

        self.funcion = funcion
        self.a = a
        self.b = b
        self.n = n
        self.semilla = semilla

    def simular(self):

        rng = np.random.default_rng(self.semilla)

        u = rng.random(self.n)

        x = self.a + (self.b - self.a) * u

        alturas = self.funcion.evaluar(x)

        areas = (self.b - self.a) * alturas / self.n

        self.estimacion = np.sum(areas)

        self.exacta = self.funcion.integral_exacta(self.a, self.b)

        self.error_absoluto = abs(self.exacta - self.estimacion)

        convergencia = (
            (self.b - self.a) * np.cumsum(alturas)
            / np.arange(1, self.n + 1)
        )

        self.resultados = pd.DataFrame({
            "Replica": np.arange(1, self.n + 1),
            "U": u,
            "X": x,
            "Altura": alturas,
            "Area": areas,
            "Convergencia": convergencia
        })

        return self.resultados
