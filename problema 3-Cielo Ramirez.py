# Problema 3: Inventario - Reabastecimiento
# Matriz: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]

inventario = [
    ["001", "Camiseta básica unicolor", 18, 20],
    ["002", "Sudadera", 10, 15],
    ["003", "Pantalón jean", 12, 15],
    ["004", "Medias pack x3", 22, 25],
    ["005", "Gorro de lana", 9, 10],
    ["006", "Chaqueta ligera", 30, 15]
]

def calcular_pedido(inventario):
    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        if stock_actual < stock_minimo:
            cantidad_pedir = stock_minimo - stock_actual
        else:
            cantidad_pedir = 0
        print(f"{nombre}: {cantidad_pedir} unidades por pedir")

calcular_pedido(inventario)
