
#  MENÚ DE RESTAURANTE CON PROMOCIONES

# Matriz: [Nombre, Categoria, Precio Base]
menu = [
    ["Limonada de coco",    "Bebidas",          9500],
    ["Jugo de maracuyá",    "Bebidas",          7000],
    ["Agua mineral",        "Bebidas",          4500],
    ["Bandeja paisa",       "Plato Principal",  32000],
    ["Filete de tilapia",   "Plato Principal",  28000],
    ["Caldo de costilla",   "Sopas",            12000],
    ["Patacones con hogao", "Entradas",         9000],
    ["Ensalada mixta",      "Entradas",         6500],
    ["Torta de chocolate",  "Postres",          11000],
    ["Café tinto",          "Bebidas",          3000],
]

CATEGORIA_PROMO = "Bebidas"
UMBRAL          = 8000
DESCUENTO       = 0.15



# Calcula el precio final aplicando la promoción si corresponde

def calcular_precio_final(producto, categoria_promo, umbral, descuento):
    _, categoria, precio_base = producto  # desempaquetamos la fila

    aplica_promo = (categoria == categoria_promo) and (precio_base > umbral)
    precio_final = precio_base * (1 - descuento) if aplica_promo else precio_base

    return round(precio_final)



def mostrar_menu():
    print("\n" + "=" * 52)
    print(f"  {'#':<4} {'Producto':<22} {'Precio':>8}  ")
    print("-" * 52)
    for i, producto in enumerate(menu, start=1):
        nombre, categoria, precio = producto
        print(f"  {i:<4} {nombre:<22} ${precio:>7,}  {categoria}")
    print("=" * 52)
    print(f"  Promo: -{int(DESCUENTO*100)}% en {CATEGORIA_PROMO} mayores a ${UMBRAL:,}")
    print("=" * 52)



def pedir_eleccion():
    while True:
        try:
            opcion = int(input("\n  Elige un número del menú (0 para salir): "))
            if opcion == 0:
                return None
            if 1 <= opcion <= len(menu):
                return menu[opcion - 1]
            print(f"  Ingresa un número entre 1 y {len(menu)}.")
        except ValueError:
            print("  Eso no es un número válido.")



def mostrar_resultado(producto):
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL, DESCUENTO)
    ahorro = precio_base - precio_final

    print("\n" + "-" * 52)
    print(f"  Producto  : {nombre}")
    print(f"  Categoría : {categoria}")
    print(f"  Precio base : ${precio_base:,}")

    if ahorro > 0:
        print(f"  Precio final: ${precio_final:,}   Ahorraste ${ahorro:,}")
    else:
        print(f"  Precio final: ${precio_final:,}  (sin promoción)")
    print("-" * 52)



def main():
    print("\n  Bienvenido al Restaurante")

    while True:
        mostrar_menu()
        producto = pedir_eleccion()

        if producto is None:
            print("\n  ¡Hasta pronto!\n")
            break

        mostrar_resultado(producto)
        input("\n  Presiona Enter para continuar...")

main()