from libro import Libro

class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamañoMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamañoMB = tamañoMB

    def prestar(self):
        print(f"{self.titulo} es digital y siempre está disponible")
