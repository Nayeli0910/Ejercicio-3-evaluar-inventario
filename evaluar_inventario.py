
stock = [
    ["1727", "Coca-Cola", 8, 20],
    ["8515", "Pepsi", 150, 15],
    ["3928", "Fanta", 200, 10],
    ["6452", "Doritos", 5, 38],
    ["9164", "Chocolatina", 80, 25],
    ["2836", "Galletas", 10, 40],
]

def determinar_cantidad_a_surtir(stock):
    cantidad_a_surtir = []
    for producto in stock:
        codigo_articulo, nombre, stock_actual, stock_minimo = producto
        if stock_actual < stock_minimo:
            cantidad_a_surtir.append((codigo_articulo, nombre, stock_minimo - stock_actual))
        else:
            cantidad_a_surtir.append((codigo_articulo, nombre, 0))
    return cantidad_a_surtir

cantidad_a_surtir = determinar_cantidad_a_surtir(stock)

for codigo_articulo, nombre, cantidad in cantidad_a_surtir:
    print(f"Código: {codigo_articulo}, Nombre: {nombre}, Cantidad a surtir: {cantidad}")