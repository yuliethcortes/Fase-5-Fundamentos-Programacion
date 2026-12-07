# ======================================================
# FASE 5 - PROBLEMA 3
# Inventario y reabastecimiento de artículos
# ======================================================

# Matriz:
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [101, "Teclado", 8, 15],
    [102, "Mouse", 20, 15],
    [103, "Monitor", 3, 10],
    [104, "Impresora", 5, 5],
    [105, "Auriculares", 2, 8]
]

# Función para calcular la cantidad a pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

print("=" * 60)
print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 60)

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(
        stock_actual,
        stock_minimo
    )

    print(f"\nCódigo: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")

print("\nProceso finalizado.")