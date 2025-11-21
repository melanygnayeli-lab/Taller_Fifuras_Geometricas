from rectangulo import Rectangulo
from cuadrado import Cuadrado

def sumar_areas(figuras):
    total = 0
    for f in figuras:
        total += f.area()
    return total

def sumar_perimetros(figuras):
    total = 0
    for f in figuras:
        total += f.perimetro()
    return total

if __name__ == '__main__':
    c1= Cuadrado(5)
    c2= Cuadrado(-3)
    r1= Rectangulo(4, 6)
    r2= Rectangulo(0,8)

    figuras = [c1, c2, r1, r2]

    for f in figuras:
        print(f)
        print(f.area())
        print(f.perimetro())
        print("-" * 30)

    print("suma de areas:", sumar_areas(figuras))
    print("suma de perimetros:", sumar_perimetros(figuras))
