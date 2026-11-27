# Problema 3: Inventario - Reabastecimiento
# Formato: [Código, Nombre, Stock actual, Stock mínimo, Stock ideal]

inventario = [
    ["R001", "Camiseta básica unicolor", 8, 15, 40],
    ["R002", "Sudadera", 10, 12, 25],
    ["R003", "Pantalón jean", 5, 10, 25],
    ["R004", "Medias pack x3", 12, 15, 40],
    ["R005", "Gorro de lana", 4, 8, 15],
    ["R006", "Chaqueta ligera", 18, 12, 20]
]

def cantidad_a_pedir(stock_actual, stock_minimo, stock_ideal):
    # Si está por debajo del mínimo, pedimos hasta llegar al ideal
    if stock_actual < stock_minimo:
        return stock_ideal - stock_actual
    else:
        return 0

print("=== ARTÍCULOS A REABASTECER ===")
for codigo, nombre, actual, minimo, ideal in inventario:
    pedir = cantidad_a_pedir(actual, minimo, ideal)
    print(f"{nombre}: {pedir} unidades por pedir")