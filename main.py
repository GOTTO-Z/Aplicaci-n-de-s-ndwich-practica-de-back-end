from sandwich_pollo import SandwichPollo
from sandwich import Sandwich
from sandwich_carne import SandwichCarne
from pedido import Pedido

def main():
    #CREACIÓN DE SANDWICHES
    sandwich_pollo = SandwichPollo("Pollo Crispy", 19000, "Pollo Crispy, lechuga, tomate y queso", True, "Crispy")

    sandwich_carne = SandwichCarne("Sandich de Perro", 2500, "Queso, carne, pam, tomate y arroz", True, "Perro")

    #CREAR PEDIDOS
    pedido_1 = Pedido(1999)

    pedido_1.agregar_sandwich(sandwich_carne)
    pedido_1.agregar_sandwich(sandwich_pollo)


    print("\n ---- SANDWICH DE POLLO ----")
    print(sandwich_pollo.obtener_descripcion())


    print("Precio final: ", sandwich_pollo.obtener_precio_final())
    print("Salsa: ", sandwich_pollo.obtener_salsa())

    print("\n ===PEDIDO===")
    print("Cantidad de sandwichs: ", pedido_1.obtener_cantidad())
    print("Total pedido: ", pedido_1.calcular_total())

if __name__ == "__main__":
    main()