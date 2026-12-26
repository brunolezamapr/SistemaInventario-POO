
from descriptores import ValidarPositivo,ValidarNoNegativo

class Producto:
    #aplicacion del descriptor para validar el precio
    precio = ValidarPositivo("precio")
    stock_minimo = ValidarNoNegativo("stock_minimo")
    def __init__(self,codigo:str,nombre:str,precio:float,stock:int,stock_minimo:int = 0):

        if not  Producto.es_codigo_valido(codigo):
            raise ValueError("El código no es valido")
        self._codigo = codigo.strip().upper()
        self.nombre = nombre.strip()
        self.precio = precio
        self._stock = stock
        self.stock_minimo = stock_minimo

    #Getter de stock

    @property 
    def codigo(self) -> str:
        return self._codigo
    
    @property
    def stock(self) -> int:
        return self._stock

    #Setter de stock con validación adicional
    @stock.setter
    def stock(self,nuevo_stock: int):
        if isinstance(nuevo_stock,bool) or  not isinstance(nuevo_stock,int) or nuevo_stock < 0:
            raise ValueError("El stock no puede ser negativo")

        self._stock = nuevo_stock

    @stock.deleter 
    def stock(self):
        print("Eliminado el stock...")
        self._stock = 0

    #Dunder method para representar la información legible
    def __repr__(self) -> str:
        return f"Producto(codigo = {self.codigo},nombre={self.nombre}, precio={self.precio})"

    @staticmethod
    def es_codigo_valido(codigo:str) -> bool: 

        if not isinstance(codigo,str):
            return False
        
        return len(codigo.strip()) >= 3 and  codigo.strip().replace("-","").isalnum()

    @property
    def necesita_reabastecer(self) -> bool:
        return self.stock <= self.stock_minimo 

    @classmethod 
    def desde_csv(cls,linea_csv: str) -> "Producto":
        partes  = [p.strip() for p in linea_csv.split(",")]

        if len(partes) != 5:
             raise ValueError(
                "Debe tener el siguiente formato: Código,Nombre,Precio,Stock,Stock Minimo"
            )

        codigo = partes[0] 
        nombre = partes[1]
        precio = float(partes[2])
        stock = int(partes[3])
        stock_minimo = int(partes[4])

        return cls(codigo,nombre,precio,stock,stock_minimo)
            
    def __repr__(self) -> str:
        return (
            f"Producto(codigo='{self.codigo}', nombre='{self.nombre}', "
            f"precio={self.precio}, stock={self.stock})"
        )        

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

        
