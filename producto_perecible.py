
# TODO: ⛹🏽‍♀️⛹🏽‍♀️⛹🏽‍♀️ EJERCICIO⛹🏽‍♀️⛹🏽‍♀️⛹🏽‍♀️⛹🏽‍♀️
# Con los conocimientos adquiridos crea la clase ProductoPerecible que debe heredad de padre Producto.
# → en __init__ el Atributo extra es "dias_vencimiento" TDD (int), que son Días hasta el vencimiento desde hoy, 
#  pásalo como a timedelta() para crear la fecha_vencimiento con .strftime("%Y-%m-%d"), pues debemos guárdalo como texto.
#*Metodos con POLIMORFISMO: 
# → calcular_precio_venta() FLOAT: con 40% de ganancia
# → necesita_reabastecimiento() BOOL: Reabastecer si stock < 15 

#*Metodos propidos:
# → dias_para_vencer(): INT: Calcula y retorna los días restantes hasta el vencimiento,
# seria (self.fecha_vencimiento - hoy).days, ambos deben ser TDD datetime, 
# RETORNA los dias que faltan o 0 si ya ha vencido.
# → esta_proximo_a_vencer(), BOOL: condcion: dias_para_vencer() <= 7

#*Metodos con POLIMORFISMO: 
# → generar_descripcion() STR: Descripción específica para perecederos, 
# genera unmnesaje con los dias_para_vencer() y concatenas el siguiente texto extra al final " ⚠️ PRÓXIMO A VENCER", 
# siempre que: esta_proximo_a_vencer == True
# → to_dict() DICT: Convierte a dict y lo retorna, incluyendo: 'fecha_vencimiento' = self.fecha_vencimiento y 'tipo' = 'perecible'
 # → def __str__(), STR: agrega Vence: {self.fecha_vencimiento}

#* Clase ProductoPerecible (hereda de Producto): Representa productos con fecha de vencimiento
from producto import Producto
from datetime import datetime, timedelta

class ProductoPerecible(Producto):
    #* Productos perecederos con: fecha de vencimiento (atr extra:'dias_vencimiento')
    def __init__(self, codigo, nombre, precio_compra, cantidad_stock, dias_vencimiento):
        #* Atr EXTRA:dias_vencimiento (int): Días hasta el vencimiento desde hoy
        
        super().__init__(codigo, nombre, precio_compra, cantidad_stock)
        self.fecha_vencimiento = (datetime.now() + timedelta(days=dias_vencimiento)).strftime("%Y-%m-%d") #* strftime = datetime → texto
        #* explicacion: Genera objeto datetime de fecha futura, con timedelta(atr int dias_vencimiento)
        #  datetime.now() → 2025-10-15 14:30:25.123456
        # timedelta(days=dias_vencimiento) →  Crea un objeto que representa una diferencia de tiempo.
        # datetime.now() + timedelta(days=dias_vencimiento) →  SUMA la fecha actual + los días especificados
        # Ejemplo: 15 de octubre de 2025 + dias_vencimiento: 30 =  14 de noviembre de 2025
        # .strftime("%Y-%m-%d") fecha formato: %Y = año con 4 dígitos (2025), %m = mes con 2 dígitos (10), %d = día con 2 dígitos (15)
        
    
    def calcular_precio_venta(self):
        #* POLIMORFISMO: Precio con 40% de ganancia (más margen por ser perecedero)
        return self.precio_compra * 1.4
    
    def necesita_reabastecimiento(self):
       #*  POLIMORFISMO: Reabastecer si stock < 15 (más crítico por vencimiento)
        return self.cantidad_stock < 15
    
    def dias_para_vencer(self):
        #* Calcula días restantes hasta el vencimiento
        hoy = datetime.now()
        vencimiento = datetime.strptime(self.fecha_vencimiento, "%Y-%m-%d") #* strptime = texto → datetime
        dias = (vencimiento - hoy).days # *Restamos: fecha de vencimiento - fecha actual, extraemos los días de esa diferencia, es un timedelta
        return max(0, dias)
        # *strptime: Es lo CONTRARIO de strftime.
        # strftime = datetime → texto
        # strptime = texto → datetime
        # self.fecha_vencimiento es un texto con formato "%Y-%m-%d" → "2025-10-20", strptime() lo convierte objeto datetime.
        #? vencimiento = datetime.strptime("2025-10-20", "%Y-%m-%d")  → 2025-10-20
        # Restamos: fecha de vencimiento - fecha actual. El resultado es un objeto timedelta (diferencia de tiempo)
        # .days extrae solo los días enteros de esa diferencia
        # max(0, dias) Retorna el valor máximo entre 0 y dias
        # Si dias es positivo (todavía no vence): retorna dias
        # Si dias es negativo (ya venció): retorna 0, evitar mostrar días negativos, simplemente muestra "0 días"
    
    def esta_proximo_a_vencer(self):
        #* Verifica si está próximo a vencer (menos de 7 días)"""
        return self.dias_para_vencer() <= 7
    
    def generar_descripcion(self):
        #* POLIMORFISMO: Descripción específica para perecederos
        dias = self.dias_para_vencer()
        alerta = " ⚠️ PRÓXIMO A VENCER" if self.esta_proximo_a_vencer() else ""
        return f"{self.nombre} - Stock: {self.cantidad_stock} - Vence en {dias} días{alerta}"
    
    def to_dict(self):
        #* Convierte a diccionario incluyendo fecha de vencimiento
        data = super().to_dict()
        data['fecha_vencimiento'] = self.fecha_vencimiento
        data['tipo'] = 'perecible'
        return data
    
    def __str__(self):
        return f"[PERECIBLE] {super().__str__()} - Vence: {self.fecha_vencimiento}"