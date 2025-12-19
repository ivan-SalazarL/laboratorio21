class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"{self.titulo} prestado correctamente")
        else:
            print(f"{self.titulo} no está disponible")

    def devolver(self):
        self.disponible = True
        print(f"{self.titulo} devuelto")
