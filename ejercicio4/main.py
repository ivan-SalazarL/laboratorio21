from libro import Libro
from libro_digital import LibroDigital
from biblioteca import Biblioteca

biblioteca = Biblioteca()

biblioteca.agregar_libro(Libro("1984", "George Orwell", 1949))
biblioteca.agregar_libro(Libro("El Quijote", "Cervantes", 1605))
biblioteca.agregar_libro(Libro("Drácula", "Bram Stoker", 1897))

biblioteca.agregar_libro(LibroDigital("Python Básico", "Juan Pérez", 2020, "PDF", 5))
biblioteca.agregar_libro(LibroDigital("Java Avanzado", "Ana López", 2021, "EPUB", 8))

biblioteca.listar_libros()
biblioteca.prestar_libro("1984")
biblioteca.prestar_libro("1984")
biblioteca.prestar_libro("Python Básico")
biblioteca.buscar_por_autor("Cervantes")
