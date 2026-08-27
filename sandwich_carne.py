from sandwich import Sandwich

class SandwichCarne(Sandwich):
    def __init__(self, nombre, precio, ingrdiente, es_combo, tipo_carne):
        super().__init__(nombre, precio, ingrdiente, es_combo)
        self.tipo_carne = tipo_carne
        
    def obtener_acompañamiento(sefl):
        if self.tipo_carne.low() == "perro":
            return "Ensalada de lechuga"
        elif self.tipo_carne.low() == "hamburguesa":
            return "Papas tabasco"
        elif self.tipo_carne == "churasco":
            return "Salsa especial"
        return "Papas fritas"
