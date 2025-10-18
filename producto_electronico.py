
#* Clase ProductoElectronico (hereda de Producto): Representa productos electrónicos con garantía
from producto import Producto
from datetime import datetime, timedelta

class ProductoElectronico(Producto):
#* Herencia en Python: Al definir una clase hija, se pasa entre paréntesis la clase padre 
# de la cual quieres heredar.
    #& Productos electrónicos con garantía (atr extra: "meses_garantia")
    def __init__(self, codigo, nombre, precio_compra, cantidad_stock, meses_garantia):  #*💡👀 Add el Arg EXTRA
        #*Arg EXTRA:meses_garantia (int): Meses de garantía del producto
        super().__init__(codigo, nombre, precio_compra, cantidad_stock)  #Llamamos al constructor PADRE
        #*  → Herencia con super():Llama al constructor (__init__) de la clase padre (Producto)
        # Inicializa todos los atributos comunes que la clase padre ya maneja
        # Evita repetir el código de asignaciones: self.codigo = atr...
        #* self.atributo_extra = valor → Atributo específico y característico de la clase hija
        # Agrega un atributo único que solo tiene esta clase hija, que No existe en la clase padre
        #? Cuantos meses de garantia (int)
        self.meses_garantia = meses_garantia 
        #? Calcular fecha de fin de garantía: fecha de hoy + tiempo = fecha futura (fin de la garantia)
        fecha_fin = datetime.now() + timedelta(days=meses_garantia * 30) #* llevar meses_garantia a dias con (*30)
        # timedelta() trabaja con unidades exactas 👀⚠️: days, hours, minutes, seconds. Por eso de meses a dias → * 30
        self.fecha_fin_garantia = fecha_fin.strftime("%Y-%m-%d") #* strftime = datetime → texto
    

    def calcular_precio_venta(self):
        #* POLIMORFISMO: Precio con 50% de ganancia (mayor margen en electrónicos)
        # Método DEBE tiene EL MISMO NOMBRE (sobrescribe a padre), pero comportamiento diferente según la clase.
        # 💡Usas polimorfismo porque:
        # Todos los productos necesitan calcular su precio
        # Conceptualmente hacen lo mismo: "obtener precio de venta"
        # Solo cambia el cálculo específico
        return self.precio_compra * 1.5
    
    def necesita_reabastecimiento(self):
        #* POLIMORFISMO: Reabastecer si stock < 5 (rotan más lento)
        return self.cantidad_stock < 5
    
    def garantia_vigente(self): #& Es de cualculo, lo necesitaremos en el sig def
        #* Verifica si la garantía está vigente
        hoy = datetime.now()
        fin_garantia = datetime.strptime(self.fecha_fin_garantia, "%Y-%m-%d") #* 👀 CON "P" → strptime = texto → datetime
        return hoy <= fin_garantia #*💡Podemos comprar fechas
        #*BOOL: Si es menor (True), tiene garantia.
    
    def generar_descripcion(self):
        #* POLIMORFISMO: Descripción específica para electrónicos
        estado_garantia = "VIGENTE ✓" if self.garantia_vigente() else "VENCIDA"
        return f"{self.nombre} - Stock: {self.cantidad_stock} - Garantía: {self.meses_garantia} meses ({estado_garantia})"
    
    def to_dict(self):
        #* POLIMORFISMO: Sobrescribe el comportamiento del padre, incluyendo "garantía"
        # El hijo hace lo mismo PERO diferente (retorna diccionario con más campos), los siguientes:
        data = super().to_dict()
        data['meses_garantia'] = self.meses_garantia
        data['fecha_fin_garantia'] = self.fecha_fin_garantia
        data['tipo'] = 'electronico'
        return data
    
    def __str__(self):
        return f"[ELECTRÓNICO] {super().__str__()} - Garantía: {self.meses_garantia} meses"