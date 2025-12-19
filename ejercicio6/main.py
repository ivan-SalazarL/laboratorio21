from geometria import Rectangulo, Triangulo, Circulo

figuras = [
    Rectangulo(4, 6),
    Triangulo(5, 3, 5, 4, 6),
    Circulo(2)
]

for figura in figuras:
    print(type(figura).__name__)
    print("Área:", figura.area())
    print("Perímetro:", figura.perimetro())
    print("-" * 20)
