"""
Clase base Producto
Representa un producto genérico del inventario
"""

from datetime import datetime

class Producto:
    """Clase base para todos los productos"""
    
    def __init__(self, codigo, nombre, precio_compra, cantidad_stock):
        """
        Inicializa un producto genérico
        
        Args:
            codigo (str): Código único del producto
            nombre (str): Nombre del producto
            precio_compra (float): Precio de compra
            cantidad_stock (int): Cantidad en inventario
        """
        self.codigo = codigo
        self.nombre = nombre
        self.precio_compra = precio_compra
        self.cantidad_stock = cantidad_stock
        self.fecha_ingreso = datetime.now().strftime("%Y-%m-%d") #& strftime = datetime → texto
    
    def calcular_precio_venta(self):
        """
        Calcula el precio de venta (método base)
        Será sobrescrito por las clases hijas (POLIMORFISMO)
        """
        return self.precio_compra * 1.3  # 30% de ganancia por defecto
        #& FLOAT:  Electronic eso * 1.5  | Perecibles es * 1.4
    
    def necesita_reabastecimiento(self):
        """
        Determina si necesita reabastecimiento (método base)
        Será sobrescrito por las clases hijas (POLIMORFISMO)
        """
        return self.cantidad_stock < 10 
        #& BOOL:  Electronico es  < 5 | Perecibles  < 15
    
    def generar_descripcion(self):
        """
        Genera descripción del producto (método base)
        Será sobrescrito por las clases hijas (POLIMORFISMO)
        """
        return f"{self.nombre} - Stock: {self.cantidad_stock}"
        #& STR:  Electrod Agrega estado de la garantia | Perecibles: Agrega Cuando vence
    
    def to_dict(self): 
        """Convierte el producto a diccionario para guardar en JSON"""
        return {
            'codigo': self.codigo,
            'nombre': self.nombre,
            'precio_compra': self.precio_compra,
            'cantidad_stock': self.cantidad_stock,
            'fecha_ingreso': self.fecha_ingreso
        }
    #& Llamado en gestor_inventario.py para hacer write en data/perecibles.json y data/electronicos.json de la instancia
    
    def __str__(self):
        return f"[{self.codigo}] {self.nombre} - ${self.calcular_precio_venta():.2f}"