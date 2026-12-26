"""
main.py - Pruebas directas con instancias de Producto enriquecido e Inventario.
"""

from modelos import Producto, Inventario

print("=" * 60)
print("1. VALIDACIÓN ESTÁTICA (@staticmethod) Y CONSTRUCTOR CSV (@classmethod)")
print("=" * 60)

# Pruebas de @staticmethod es_codigo_valido
print("¿'PROD-001' es válido?:", Producto.es_codigo_valido("PROD-001"))
print("¿'A1' es válido?:", Producto.es_codigo_valido("A1"))
print("¿12345 es válido?:", Producto.es_codigo_valido(12345))

# Instanciación normal y con @classmethod desde_csv
p1 = Producto(codigo="PROD-001", nombre="Laptop Pro 15", precio=1200.0, stock=10, stock_minimo=3)
p2 = Producto(codigo="PROD-002", nombre="Mouse Inalámbrico", precio=25.0, stock=50, stock_minimo=10)
p3 = Producto.desde_csv("PROD-003,Monitor 27,350.0,4,5")

print(f"\nInstancia 1: {p1}")
print(f"Instancia 2: {p2}")
print(f"Instancia 3 (CSV): {p3}")

print("\n" + "=" * 60)
print("2. PROPERTIES (@property, @setter, @deleter) Y DESCRIPTORES")
print("=" * 60)

# Propiedad calculada necesita_reabastecer
print(f"¿{p1.nombre} necesita reabastecer?: {p1.necesita_reabastecer}")
print(f"¿{p3.nombre} necesita reabastecer?: {p3.necesita_reabastecer}")

# Prueba de @property de solo lectura en codigo
try:
    p1.codigo = "OTRO-999"
except AttributeError as error:
    print(f"[OK - SOLO LECTURA EN CÓDIGO]: {error}")

# Prueba de @stock.deleter
del p3.stock
print(f"Stock de {p3.nombre} después de 'del p3.stock': {p3.stock}")
print(f"¿Ahora {p3.nombre} necesita reabastecer?: {p3.necesita_reabastecer}")

# Prueba de errores en descriptores y setter de stock
try:
    p1.precio = 0
except ValueError as error:
    print(f"[OK - DESCRIPTOR PRECIO]: {error}")

try:
    p1.stock_minimo = -2
except ValueError as error:
    print(f"[OK - DESCRIPTOR STOCK_MINIMO]: {error}")

try:
    p1.stock = True
except ValueError as error:
    print(f"[OK - BOOLEANO EN STOCK]: {error}")

try:
    p_invalido = Producto("X", "Cable", 10.0, 5)
except ValueError as error:
    print(f"[OK - CÓDIGO INVÁLIDO]: {error}")

print("\n" + "=" * 60)
print("3. INVENTARIO (COMPOSICIÓN, __len__ Y @property)")
print("=" * 60)

mi_inventario = Inventario()
mi_inventario.agregar_producto(p1)
mi_inventario.agregar_producto(p2)
mi_inventario.agregar_producto(p3)

print(f"Total de productos distintos en inventario: {len(mi_inventario)}")
print(f"Valor total del inventario: ${mi_inventario.valor_total_inventario:,.2f}")
print("=" * 60)