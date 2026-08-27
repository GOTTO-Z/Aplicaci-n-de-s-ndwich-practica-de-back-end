from sandwich import Sandwich

class SandwichVegetariano(Sandwich):
    def __init__(self, nombre, precio, ingrdiente, es_combo, tipo_pan, es_vegano):
        super().__init__(nombre, precio, ingrdiente, es_combo)
        self.tipo_pan = tipo_pan
        self.es_vegano = es_vegano

