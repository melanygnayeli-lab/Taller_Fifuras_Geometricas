from enum import nonmember


class FiguraGeometrica:
    def __init__(self, ancho:float, alto:float):
        self.__ancho = 1
        self.__alto = 1
        self.__ancho = ancho
        self.__alto = alto

    @property
    def ancho(self):
        return self.__ancho

    @ancho.setter
    def ancho(self, valor):
        if valor > 0:
            self.__ancho = valor
        else:
            print("Valor incorreto")
            self.__ancho =1

    @property
    def alto(self):
        return self.__alto

    @alto.setter
    def alto(self, valor):
        if valor > 0:
            self.__alto = valor
        else:
            print("Valor incorreto")
            self.__alto =1

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return None

    def __str__(self):
        return f'FigrasGeometricas: {self.__dict__.__str__()}'




