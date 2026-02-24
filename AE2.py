# -----------------------------------------
# Clase Libro (clase principal)
# -----------------------------------------
class Libro:
    """
    Representa un libro con título, autor y número de páginas.
    Implementa encapsulación mediante getters y setters.
    """

    def __init__(self, titulo, autor, paginas):
        """
        Constructor: inicializa los atributos.
        Se usa convención de atributos "privados" con guion bajo.
        """
        self._titulo = titulo
        self._autor = autor
        self._paginas = paginas

    # Métodos accesadores (getters)
    def get_titulo(self):
        return self._titulo

    def get_autor(self):
        return self._autor

    def get_paginas(self):
        return self._paginas

    # Métodos mutadores (setters) con validaciones simples
    def set_titulo(self, nuevo_titulo):
        if isinstance(nuevo_titulo, str) and nuevo_titulo.strip():
            self._titulo = nuevo_titulo
        else:
            print("Error: El título debe ser un texto no vacío.")

    def set_autor(self, nuevo_autor):
        if isinstance(nuevo_autor, str) and nuevo_autor.strip():
            self._autor = nuevo_autor
        else:
            print("Error: El autor debe ser un texto no vacío.")

    def set_paginas(self, nuevas_paginas):
        if isinstance(nuevas_paginas, int) and nuevas_paginas > 0:
            self._paginas = nuevas_paginas
        else:
            print("Error: Las páginas deben ser un número entero positivo.")


# -----------------------------------------
# Relación de Colaboración: Biblioteca
# -----------------------------------------
class Biblioteca:
    """
    Colabora con Libro: contiene una lista de libros, pero los libros pueden existir
    independientemente de la biblioteca. Relación débil (colaboración).
    """

    def __init__(self):
        self.libros = []  # Atributo público para simplificar; podría ser privado con getters

    def agregar_libro(self, libro):
        """Agrega un objeto Libro a la colección."""
        if isinstance(libro, Libro):
            self.libros.append(libro)
            print(f"Libro '{libro.get_titulo()}' agregado a la biblioteca.")
        else:
            print("Error: Solo se pueden agregar objetos de tipo Libro.")

    def mostrar_libros(self):
        """Muestra los títulos de todos los libros en la biblioteca."""
        if not self.libros:
            print("La biblioteca está vacía.")
        else:
            print("Libros en la biblioteca:")
            for i, libro in enumerate(self.libros, 1):
                print(f"{i}. {libro.get_titulo()} - {libro.get_autor()} ({libro.get_paginas()} páginas)")


# -----------------------------------------
# Relación de Composición: Estante
# -----------------------------------------
class Estante:
    """
    Relación de composición con Libro: los libros se crean dentro del estante o se añaden,
    pero si el estante se elimina, los libros también (en la lógica de negocio).
    En este ejemplo, simulamos que el estante "posee" los libros, y no se pueden
    compartir entre estantes sin una referencia externa.
    """

    def __init__(self, capacidad):
        """
        Constructor: recibe la capacidad máxima del estante.
        La lista de libros se inicializa vacía.
        """
        self._libros = []  # Atributo privado
        self._capacidad = capacidad

    def agregar_libro(self, libro):
        """Agrega un libro si hay espacio."""
        if len(self._libros) < self._capacidad:
            if isinstance(libro, Libro):
                self._libros.append(libro)
                print(f"Libro '{libro.get_titulo()}' colocado en el estante.")
            else:
                print("Error: Solo se pueden agregar objetos de tipo Libro.")
        else:
            print("El estante está lleno. No se puede agregar más libros.")

    def mostrar_libros(self):
        """Muestra los libros en el estante."""
        if not self._libros:
            print("El estante está vacío.")
        else:
            print("Libros en el estante:")
            for i, libro in enumerate(self._libros, 1):
                print(f"{i}. {libro.get_titulo()} - {libro.get_autor()} ({libro.get_paginas()} páginas)")

    # Método adicional para mostrar la capacidad
    def capacidad_disponible(self):
        return self._capacidad - len(self._libros)


# -----------------------------------------
# Prueba del código
# -----------------------------------------
if __name__ == "__main__":
    # 1. Crear objetos de la clase Libro
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 496)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)
    libro3 = Libro("1984", "George Orwell", 328)

    # Probar setters y getters
    print("=== Datos de libro1 ===")
    print(f"Título: {libro1.get_titulo()}")
    print(f"Autor: {libro1.get_autor()}")
    print(f"Páginas: {libro1.get_paginas()}")

    libro1.set_titulo("Cien años de soledad (Edición especial)")
    print(f"Nuevo título: {libro1.get_titulo()}")

    # 2. Crear Biblioteca y agregar libros
    biblioteca = Biblioteca()
    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.mostrar_libros()

    # 3. Crear Estante y agregar libros
    estante = Estante(capacidad=2)  # Estante con capacidad para 2 libros
    estante.agregar_libro(libro2)
    estante.agregar_libro(libro3)
    estante.agregar_libro(libro1)  # Este no debería entrar (capacidad llena)
    estante.mostrar_libros()
    print(f"Capacidad disponible en el estante: {estante.capacidad_disponible()}")