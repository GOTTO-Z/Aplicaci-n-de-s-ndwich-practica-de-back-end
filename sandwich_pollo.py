from sandwich import Sandwich

class SandwichPollo(Sandwich):
    def __init__(self, nombre, precio, ingrdiente, es_combo, tipo_pollo):
        super().__init__(nombre, precio, ingrdiente, es_combo)
        self.tipo_pollo = tipo_pollo

    def obtener_salsa(self):
        if self.tipo_pollo.lower() == "crispy":
            return "Salsa BBQ"
        elif self.tipo_pollo.lower() == "grillado":
            return "Salsa de Ajo"
        return "Mayonesa"
