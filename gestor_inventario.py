
#* CLASE: Gestor de Inventario
#* Maneja operaciones CRUD y generación de reportes

import json
import os
from datetime import datetime
from producto_perecible import ProductoPerecible
from producto_electronico import ProductoElectronico

class GestorInventario:
    """Gestiona el inventario completo"""
    
    def __init__(self):
        self.perecibles = []
        self.electronicos = []
        self.crear_carpetas()
    
    def crear_carpetas(self):
        """Crea las carpetas necesarias si no existen"""
        os.makedirs('data', exist_ok=True)
        os.makedirs('reportes', exist_ok=True)
    
    #* ========== OPERACIONES CRUD ==========
    
    def cargar_datos(self):
        """Carga productos desde archivos JSON"""
        #& Cargar perecibles
        try:
            with open('data/perecibles.json', 'r', encoding='utf-8') as f:
                datos = json.load(f) #leer el contenido del parametro JSON "f" y lo converte en un obj Py(dict o list, según el JSON)
                self.perecibles = []
                for item in datos:
                    #* Calcular días hasta vencimiento
                    fecha_venc = datetime.strptime(item['fecha_vencimiento'], "%Y-%m-%d") # strptime de text → datetime
                    dias = (fecha_venc - datetime.now()).days
                    
                    prod = ProductoPerecible(
                        item['codigo'],
                        item['nombre'],
                        item['precio_compra'],
                        item['cantidad_stock'],
                        max(0, dias)
                    )
                    self.perecibles.append(prod)
        except FileNotFoundError:
            self.perecibles = []
        
        #& Cargar electrónicos
        try:
            with open('data/electronicos.json', 'r', encoding='utf-8') as f:
                datos = json.load(f)
                self.electronicos = []
                for item in datos:
                    prod = ProductoElectronico(
                        item['codigo'],
                        item['nombre'],
                        item['precio_compra'],
                        item['cantidad_stock'],
                        item['meses_garantia']
                    )
                    self.electronicos.append(prod)
        except FileNotFoundError:
            self.electronicos = []
    
    def guardar_datos(self):
        """Guarda productos en archivos JSON"""
        # Guardar perecibles
        with open('data/perecibles.json', 'w', encoding='utf-8') as f:
            datos = [p.to_dict() for p in self.perecibles]
            json.dump(datos, f, indent=4, ensure_ascii=False)
        
        # Guardar electrónicos
        with open('data/electronicos.json', 'w', encoding='utf-8') as f:
            datos = [e.to_dict() for e in self.electronicos]
            json.dump(datos, f, indent=4, ensure_ascii=False)
    
    def agregar_perecible(self, codigo, nombre, precio_compra, cantidad, dias_venc):
        """Agrega un producto perecedero"""
        producto = ProductoPerecible(codigo, nombre, precio_compra, cantidad, dias_venc)
        self.perecibles.append(producto)
        self.guardar_datos()
        return True
    
    def agregar_electronico(self, codigo, nombre, precio_compra, cantidad, meses_gar):
        """Agrega un producto electrónico"""
        producto = ProductoElectronico(codigo, nombre, precio_compra, cantidad, meses_gar)
        self.electronicos.append(producto)
        self.guardar_datos()
        return True
    
    def buscar_producto(self, codigo):
        """Busca un producto por código"""
        for p in self.perecibles:
            if p.codigo == codigo:
                return p
        for e in self.electronicos:
            if e.codigo == codigo:
                return e
        return None
    
    def eliminar_producto(self, codigo):
        """Elimina un producto por código"""
        self.perecibles = [p for p in self.perecibles if p.codigo != codigo]
        self.electronicos = [e for e in self.electronicos if e.codigo != codigo]
        self.guardar_datos()
    
    def actualizar_stock(self, codigo, nueva_cantidad):
        """Actualiza el stock de un producto"""
        producto = self.buscar_producto(codigo)
        if producto:
            producto.cantidad_stock = nueva_cantidad
            self.guardar_datos()
            return True
        return False
    
    # ========== REPORTES ==========
    
    def generar_reporte_inventario_completo(self):
        """Genera reporte TXT del inventario completo"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"reportes/inventario_completo_{timestamp}.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("REPORTE DE INVENTARIO COMPLETO\n")
            f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*70 + "\n\n")
            
            # Productos Perecibles
            f.write("--- PRODUCTOS PERECIBLES ---\n\n")
            for p in self.perecibles:
                f.write(f"Código: {p.codigo}\n")
                f.write(f"Nombre: {p.nombre}\n")
                f.write(f"Precio Compra: ${p.precio_compra:.2f}\n")
                f.write(f"Precio Venta: ${p.calcular_precio_venta():.2f}\n")
                f.write(f"Stock: {p.cantidad_stock}\n")
                f.write(f"Vencimiento: {p.fecha_vencimiento} ({p.dias_para_vencer()} días)\n")
                f.write("-"*50 + "\n")
            
            # Productos Electrónicos
            f.write("\n--- PRODUCTOS ELECTRÓNICOS ---\n\n")
            for e in self.electronicos:
                f.write(f"Código: {e.codigo}\n")
                f.write(f"Nombre: {e.nombre}\n")
                f.write(f"Precio Compra: ${e.precio_compra:.2f}\n")
                f.write(f"Precio Venta: ${e.calcular_precio_venta():.2f}\n")
                f.write(f"Stock: {e.cantidad_stock}\n")
                f.write(f"Garantía: {e.meses_garantia} meses\n")
                f.write("-"*50 + "\n")
            
            # Totales
            total_productos = len(self.perecibles) + len(self.electronicos)
            valor_total = sum(p.precio_compra * p.cantidad_stock for p in self.perecibles)
            valor_total += sum(e.precio_compra * e.cantidad_stock for e in self.electronicos)
            
            f.write(f"\n{'='*70}\n")
            f.write(f"TOTAL DE PRODUCTOS: {total_productos}\n")
            f.write(f"VALOR TOTAL INVENTARIO: ${valor_total:,.2f}\n")
            f.write(f"{'='*70}\n")
        
        return nombre_archivo
    
    def generar_reporte_bajo_stock(self):
        """Genera reporte de productos que necesitan reabastecimiento"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"reportes/bajo_stock_{timestamp}.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("REPORTE DE PRODUCTOS CON BAJO STOCK\n")
            f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*70 + "\n\n")
            
            productos_bajo_stock = []
            
            for p in self.perecibles:
                if p.necesita_reabastecimiento():
                    productos_bajo_stock.append(p)
            
            for e in self.electronicos:
                if e.necesita_reabastecimiento():
                    productos_bajo_stock.append(e)
            
            if productos_bajo_stock:
                for prod in productos_bajo_stock:
                    f.write(f"{prod.generar_descripcion()}\n")
                    f.write(f"  ⚠️ REABASTECER - Stock actual: {prod.cantidad_stock}\n")
                    f.write("-"*50 + "\n")
            else:
                f.write("✓ No hay productos con bajo stock\n")
        
        return nombre_archivo
    
    def generar_reporte_proximos_vencer(self):
        """Genera reporte de productos perecederos próximos a vencer"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"reportes/proximos_vencer_{timestamp}.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("REPORTE DE PRODUCTOS PRÓXIMOS A VENCER\n")
            f.write(f"Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*70 + "\n\n")
            
            proximos_vencer = [p for p in self.perecibles if p.esta_proximo_a_vencer()]
            
            if proximos_vencer:
                for p in proximos_vencer:
                    f.write(f"⚠️ {p.nombre}\n")
                    f.write(f"   Código: {p.codigo}\n")
                    f.write(f"   Vence en: {p.dias_para_vencer()} días\n")
                    f.write(f"   Fecha vencimiento: {p.fecha_vencimiento}\n")
                    f.write(f"   Stock: {p.cantidad_stock}\n")
                    f.write("-"*50 + "\n")
            else:
                f.write("✓ No hay productos próximos a vencer\n")
        
        return nombre_archivo
    
    def obtener_todos_productos(self):
        """Retorna lista combinada de todos los productos"""
        return self.perecibles + self.electronicos