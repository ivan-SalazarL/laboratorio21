class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        for libro in self.libros:
            estado = "Disponible" if libro.disponible else "No disponible"
            print(f"{libro.titulo} - {libro.autor} ({estado})")

    def buscar_por_autor(self, autor):
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                print(libro.titulo)

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.prestar()
                return
        print("Libro no encontrado")
