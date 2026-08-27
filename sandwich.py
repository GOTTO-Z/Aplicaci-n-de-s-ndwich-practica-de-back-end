
class Sandwich:
    def __init__(self, nombre, precio, ingrdiente, es_combo):
        self.nombre = nombre
        self.precio = precio
        self.ingrediente = ingrdiente
        self.es_combo = es_combo

    def obtener_precio_final(self):
        if self.es_combo:
            return self.precio + 2000
        return self.precio

    def obtener_descripcion(self):
        return f"{self.nombre}: {self.ingrediente}"