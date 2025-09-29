
class PilaLibros:
    def __init__(self):
        self.libros = []

    def push(self, libro):
        """Coloca un libro encima de la pila"""
        self.libros.append(libro)
        print(f"Se agregó el libro: '{libro}'")

    def pop(self):
        """Quita el último libro agregado"""
        if self.esta_vacia():
            print("No hay libros en la pila")
            return None
        libro = self.libros.pop()
        print(f"Se retiró el libro: '{libro}'")
        return libro

    def peek(self):
        """Muestra el libro que está hasta arriba"""
        if self.esta_vacia():
            print("No hay libros en la pila")
            return None
        return self.libros[-1]

    def esta_vacia(self):
        """Verifica si no hay libros"""
        return len(self.libros) == 0

    def mostrar(self):
        """Muestra toda la pila de libros"""
        if self.esta_vacia():
            print("La pila está vacía")
        else:
            print("Pila de libros (de abajo hacia arriba):")
            for libro in self.libros:
                print(" -", libro)


# Ejemplo de uso
pila = PilaLibros()
pila.push("El Principito")
pila.push("Cien años de soledad")
pila.push("Don Quijote de la Mancha")

print("\nEstado actual de la pila:")
pila.mostrar()

print("\nLibro en la cima:", pila.peek())

print("\nQuitando un libro...")
pila.pop()

print("\nEstado actual de la pila:")
pila.mostrar()

