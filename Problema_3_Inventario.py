# Nombre: Laura Vanesa Pedroza Escobar
# Grupo: 57
# Programa: Ingeniería en sistemas
# Centro: Santa Marta

# Matriz de inventario

inventario =[
    ["A01","Teclado", 5, 15],
    ["A02","Mouse", 20, 10],
    ["A03","Monitor", 3, 8],
    ["A04","Audifonos", 4, 12],
    ["A05","Memoria USB", 15, 20]
]

# Funcion para calcular la cantidad que se debe solicitar

def calcular_cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad

# Mostrar los resultados del inventario

print("\n          CONTROL DE INVENTARIO")
print("---------------------------------------------------------------")
print("Codigo   Articulo       Stock actual   Stock minimo   Solicitar")
print("---------------------------------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_solicitar = calcular_cantidad(stock_actual, stock_minimo)

    print(f"{codigo:<9}{nombre:<15}{stock_actual:<15}{stock_minimo:<15}{cantidad_solicitar}")

print("---------------------------------------------------------------")
