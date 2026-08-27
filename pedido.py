
class Pedido:
    def __init__(self, numero):
        self.numero = numero
        self.sandwichs = []

    def agregar_sandwich(self, sandwich):
        self.sandwichs.append(sandwich)
        print(f"{sandwich.nombre} ha sido agregado")

    def obtener_cantidad(self):
        return len(self.sandwichs)

    def calcular_total(self):
        total = 0

        for sandwich in self.sandwichs:
            total += sandwich.obtener_precio_final()
        return total