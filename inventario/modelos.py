
from descriptores import ValidarPositivo

class Producto:
    #aplicacion del descriptor para validar el precio
    precio = ValidarPositivo("precio")

    def __init__(self,codigo:str,nombre:str,precio:float,stock:int):

        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self._stock = stock

    #Getter de stock
    @property
    def stock(self) -> int:
        return self._stock

    #Setter de stock con validación adicional
    @stock.setter
    def stock(self,nuevo_stock: int):
        if nuevo_stock <= 0:
            raise ValueError("El stock no puede ser negativo")

        self._stock = nuevo_stock

    #Dunder method para representar la información legible
    def __repr__(self) -> str:
        return f"Producto(codigo = {self.codigo},nombre={self.nombre}, precio={self.precio})"


class Inventario:

    """Clase contenedora que aplica Composición manejando múltiples productos"""

    def __init__(self):
        self._productos = {}

    def agregar_producto(self,producto:Producto):
        self._productos[producto.codigo] = producto

    @property
    def valor_total_inventario(self) -> float:
        """Propiedad calculada dinámicamente"""
        return sum(p.precio * p.stock for p in self._productos.values())

    def __len__(self) -> int: 
        """Dunder method para obtener la cantidad total de productos distintos"""
        return len(self._productos)

        
