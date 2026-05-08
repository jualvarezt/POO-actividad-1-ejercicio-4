class NumeroPotencia:
    def __init__(self, valor):
        self.valor = valor

    def calcular_cuadrado(self):
        return self.valor ** 2

    def calcular_cubo(self):
        return self.valor ** 3

    def mostrar_resultados(self):
        cuadrado = self.calcular_cuadrado()
        cubo = self.calcular_cubo()

        print(f"El cuadrado es: {cuadrado}")
        print(f"El cubo es:     {cubo}")

numero = float(input("Ingrese un numero: "))
operacion = NumeroPotencia(numero)
operacion.mostrar_resultados()
