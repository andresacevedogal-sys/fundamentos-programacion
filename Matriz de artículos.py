# Matriz de artículos:
# [Código, Nombre, Stock Actual, Stock Mínimo Requerido]

inventario = [
    ["A101", "Cuadernos", 8, 15],
    ["A102", "Lápices", 20, 10],
    ["A103", "Borradores", 5, 12],
    ["A104", "Marcadores", 3, 8],
    ["A105", "Reglas", 10, 10]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Salida
print("LISTA DE PEDIDOS")
print("---------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)
    
    print("Artículo:", nombre, "- Cantidad a pedir:", cantidad_pedir)