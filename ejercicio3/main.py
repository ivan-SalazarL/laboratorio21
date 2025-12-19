from figuras import Rectangulo, Triangulo, Circulo

figuras = [
    Rectangulo(5, 4),
    Triangulo(6, 3, 4, 5, 6),
    Circulo(3)
]

for figura in figuras:
    print("Figura:", type(figura).__name__)
    print("Área:", figura.area())
    print("Perímetro:", figura.perimetro())
    print("-" * 25)
