


from modelos import Inventario,Producto

producto1 = Producto(codigo="1234",nombre="Gorra",precio=200,stock=3)
producto2 = Producto(codigo="2356",nombre="Tenis",precio=750,stock=6)
producto3 = Producto(codigo="3467",nombre="Playera",precio=400,stock=2)

print(producto1)
print(producto2)   
print(producto3)

   
inventario = Inventario()

inventario.agregar_producto(producto1)
inventario.agregar_producto(producto2)
inventario.agregar_producto(producto3)

print(inventario.valor_total_inventario)