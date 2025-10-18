"""
Interfaz Gráfica Simple usando Tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from gestor_inventario import GestorInventario
import os

class InterfazInventario:
    """Interfaz gráfica para el sistema de inventario"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Inventario")
        self.root.geometry("900x600")
        self.gestor = GestorInventario()
        self.gestor.cargar_datos()
        
        self.crear_interfaz()
        self.actualizar_lista()
    
    def crear_interfaz(self):
        """Crea todos los elementos de la interfaz"""
        
        # Frame principal con pestañas
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña 1: Inventario
        tab_inventario = ttk.Frame(notebook)
        notebook.add(tab_inventario, text='📦 Inventario')
        
        # Pestaña 2: Agregar Producto
        tab_agregar = ttk.Frame(notebook)
        notebook.add(tab_agregar, text='➕ Agregar Producto')
        
        # Pestaña 3: Reportes
        tab_reportes = ttk.Frame(notebook)
        notebook.add(tab_reportes, text='📊 Reportes')
        
        # Configurar cada pestaña
        self.configurar_tab_inventario(tab_inventario)
        self.configurar_tab_agregar(tab_agregar)
        self.configurar_tab_reportes(tab_reportes)
    
    def configurar_tab_inventario(self, parent):
        """Configura la pestaña de inventario"""
        
        # Frame superior con búsqueda
        frame_busqueda = ttk.Frame(parent)
        frame_busqueda.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(frame_busqueda, text="Buscar código:").pack(side='left', padx=5)
        self.entry_buscar = ttk.Entry(frame_busqueda, width=20)
        self.entry_buscar.pack(side='left', padx=5)
        
        ttk.Button(frame_busqueda, text="🔍 Buscar", 
                  command=self.buscar_producto).pack(side='left', padx=5)
        ttk.Button(frame_busqueda, text="🔄 Actualizar", 
                  command=self.actualizar_lista).pack(side='left', padx=5)
        
        # Lista de productos
        frame_lista = ttk.Frame(parent)
        frame_lista.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista)
        scrollbar.pack(side='right', fill='y')
        
        # Text widget para mostrar productos
        self.text_productos = scrolledtext.ScrolledText(
            frame_lista, 
            width=80, 
            height=20,
            font=('Courier', 10)
        )
        self.text_productos.pack(fill='both', expand=True)
        
        # Frame inferior con acciones
        frame_acciones = ttk.Frame(parent)
        frame_acciones.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(frame_acciones, text="Código:").pack(side='left', padx=5)
        self.entry_codigo_accion = ttk.Entry(frame_acciones, width=15)
        self.entry_codigo_accion.pack(side='left', padx=5)
        
        ttk.Label(frame_acciones, text="Nuevo Stock:").pack(side='left', padx=5)
        self.entry_nuevo_stock = ttk.Entry(frame_acciones, width=10)
        self.entry_nuevo_stock.pack(side='left', padx=5)
        
        ttk.Button(frame_acciones, text="✏️ Actualizar Stock", 
                  command=self.actualizar_stock).pack(side='left', padx=5)
        ttk.Button(frame_acciones, text="🗑️ Eliminar", 
                  command=self.eliminar_producto).pack(side='left', padx=5)
    
    def configurar_tab_agregar(self, parent):
        """Configura la pestaña para agregar productos"""
        
        # Frame para tipo de producto
        frame_tipo = ttk.LabelFrame(parent, text="Tipo de Producto")
        frame_tipo.pack(fill='x', padx=20, pady=10)
        
        self.tipo_producto = tk.StringVar(value="perecible")
        ttk.Radiobutton(frame_tipo, text="🍎 Perecible", 
                       variable=self.tipo_producto, 
                       value="perecible",
                       command=self.cambiar_tipo_producto).pack(side='left', padx=20, pady=10)
        ttk.Radiobutton(frame_tipo, text="💻 Electrónico", 
                       variable=self.tipo_producto, 
                       value="electronico",
                       command=self.cambiar_tipo_producto).pack(side='left', padx=20, pady=10)
        
        # Frame para datos comunes
        frame_datos = ttk.LabelFrame(parent, text="Datos del Producto")
        frame_datos.pack(fill='x', padx=20, pady=10)
        
        # Código
        ttk.Label(frame_datos, text="Código:").grid(row=0, column=0, padx=10, pady=5, sticky='e')
        self.entry_codigo = ttk.Entry(frame_datos, width=30)
        self.entry_codigo.grid(row=0, column=1, padx=10, pady=5)
        
        # Nombre
        ttk.Label(frame_datos, text="Nombre:").grid(row=1, column=0, padx=10, pady=5, sticky='e')
        self.entry_nombre = ttk.Entry(frame_datos, width=30)
        self.entry_nombre.grid(row=1, column=1, padx=10, pady=5)
        
        # Precio
        ttk.Label(frame_datos, text="Precio Compra:").grid(row=2, column=0, padx=10, pady=5, sticky='e')
        self.entry_precio = ttk.Entry(frame_datos, width=30)
        self.entry_precio.grid(row=2, column=1, padx=10, pady=5)
        
        # Cantidad
        ttk.Label(frame_datos, text="Cantidad:").grid(row=3, column=0, padx=10, pady=5, sticky='e')
        self.entry_cantidad = ttk.Entry(frame_datos, width=30)
        self.entry_cantidad.grid(row=3, column=1, padx=10, pady=5)
        
        # Frame para datos específicos
        self.frame_especifico = ttk.LabelFrame(parent, text="Datos Específicos")
        self.frame_especifico.pack(fill='x', padx=20, pady=10)
        
        # Label y entry para datos específicos (cambian según el tipo)
        self.label_especifico = ttk.Label(self.frame_especifico, text="Días hasta vencimiento:")
        self.label_especifico.grid(row=0, column=0, padx=10, pady=5, sticky='e')
        
        self.entry_especifico = ttk.Entry(self.frame_especifico, width=30)
        self.entry_especifico.grid(row=0, column=1, padx=10, pady=5)
        
        # Botón agregar
        ttk.Button(parent, text="✅ Agregar Producto", 
                  command=self.agregar_producto).pack(pady=20)
    
    def configurar_tab_reportes(self, parent):
        """Configura la pestaña de reportes"""
        
        frame_botones = ttk.Frame(parent)
        frame_botones.pack(fill='x', padx=20, pady=20)
        
        ttk.Button(frame_botones, text="📋 Inventario Completo", 
                  command=self.generar_reporte_completo).pack(fill='x', pady=5)
        ttk.Button(frame_botones, text="⚠️ Bajo Stock", 
                  command=self.generar_reporte_bajo_stock).pack(fill='x', pady=5)
        ttk.Button(frame_botones, text="⏰ Próximos a Vencer", 
                  command=self.generar_reporte_vencer).pack(fill='x', pady=5)
        ttk.Button(frame_botones, text="📁 Abrir Carpeta Reportes", 
                  command=self.abrir_carpeta_reportes).pack(fill='x', pady=5)
        
        # Área de mensajes
        frame_mensajes = ttk.LabelFrame(parent, text="Mensajes")
        frame_mensajes.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.text_mensajes = scrolledtext.ScrolledText(
            frame_mensajes,
            width=70,
            height=15,
            font=('Arial', 10)
        )
        self.text_mensajes.pack(fill='both', expand=True, padx=10, pady=10)
    
    # ========== FUNCIONES DE LA INTERFAZ ==========
    
    def cambiar_tipo_producto(self):
        """Cambia los campos específicos según el tipo de producto"""
        if self.tipo_producto.get() == "perecible":
            self.label_especifico.config(text="Días hasta vencimiento:")
        else:
            self.label_especifico.config(text="Meses de garantía:")
    
    def actualizar_lista(self):
        """Actualiza la lista de productos mostrada"""
        self.text_productos.delete('1.0', tk.END)
        
        self.text_productos.insert(tk.END, "="*80 + "\n")
        self.text_productos.insert(tk.END, "PRODUCTOS PERECIBLES\n")
        self.text_productos.insert(tk.END, "="*80 + "\n\n")
        
        for p in self.gestor.perecibles:
            self.text_productos.insert(tk.END, f"{p.generar_descripcion()}\n")
            self.text_productos.insert(tk.END, f"  Precio: ${p.calcular_precio_venta():.2f}\n")
            self.text_productos.insert(tk.END, "-"*80 + "\n")
        
        self.text_productos.insert(tk.END, "\n" + "="*80 + "\n")
        self.text_productos.insert(tk.END, "PRODUCTOS ELECTRÓNICOS\n")
        self.text_productos.insert(tk.END, "="*80 + "\n\n")
        
        for e in self.gestor.electronicos:
            self.text_productos.insert(tk.END, f"{e.generar_descripcion()}\n")
            self.text_productos.insert(tk.END, f"  Precio: ${e.calcular_precio_venta():.2f}\n")
            self.text_productos.insert(tk.END, "-"*80 + "\n")
    
    def agregar_producto(self):
        """Agrega un nuevo producto"""
        try:
            codigo = self.entry_codigo.get().strip()
            nombre = self.entry_nombre.get().strip()
            precio = float(self.entry_precio.get())
            cantidad = int(self.entry_cantidad.get())
            especifico = int(self.entry_especifico.get())
            
            if not codigo or not nombre:
                messagebox.showerror("Error", "Código y nombre son obligatorios")
                return
            
            # Verificar si el código ya existe
            if self.gestor.buscar_producto(codigo):
                messagebox.showerror("Error", "El código ya existe")
                return
            
            if self.tipo_producto.get() == "perecible":
                self.gestor.agregar_perecible(codigo, nombre, precio, cantidad, especifico)
                messagebox.showinfo("Éxito", "Producto perecible agregado correctamente")
            else:
                self.gestor.agregar_electronico(codigo, nombre, precio, cantidad, especifico)
                messagebox.showinfo("Éxito", "Producto electrónico agregado correctamente")
            
            # Limpiar campos
            self.entry_codigo.delete(0, tk.END)
            self.entry_nombre.delete(0, tk.END)
            self.entry_precio.delete(0, tk.END)
            self.entry_cantidad.delete(0, tk.END)
            self.entry_especifico.delete(0, tk.END)
            
            self.actualizar_lista()
            
        except ValueError:
            messagebox.showerror("Error", "Verifica los valores numéricos")
    
    def buscar_producto(self):
        """Busca un producto por código"""
        codigo = self.entry_buscar.get().strip()
        if not codigo:
            messagebox.showwarning("Advertencia", "Ingresa un código para buscar")
            return
        
        producto = self.gestor.buscar_producto(codigo)
        if producto:
            info = f"""
Producto encontrado:

Código: {producto.codigo}
Nombre: {producto.nombre}
Precio Compra: ${producto.precio_compra:.2f}
Precio Venta: ${producto.calcular_precio_venta():.2f}
Stock: {producto.cantidad_stock}

{producto.generar_descripcion()}
            """
            messagebox.showinfo("Producto Encontrado", info)
        else:
            messagebox.showwarning("No Encontrado", f"No existe producto con código: {codigo}")
    
    def actualizar_stock(self):
        """Actualiza el stock de un producto"""
        try:
            codigo = self.entry_codigo_accion.get().strip()
            nuevo_stock = int(self.entry_nuevo_stock.get())
            
            if not codigo:
                messagebox.showwarning("Advertencia", "Ingresa un código")
                return
            
            if self.gestor.actualizar_stock(codigo, nuevo_stock):
                messagebox.showinfo("Éxito", f"Stock actualizado a {nuevo_stock}")
                self.actualizar_lista()
                self.entry_codigo_accion.delete(0, tk.END)
                self.entry_nuevo_stock.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Producto no encontrado")
        except ValueError:
            messagebox.showerror("Error", "El stock debe ser un número entero")
    
    def eliminar_producto(self):
        """Elimina un producto"""
        codigo = self.entry_codigo_accion.get().strip()
        if not codigo:
            messagebox.showwarning("Advertencia", "Ingresa un código")
            return
        
        if messagebox.askyesno("Confirmar", f"¿Eliminar producto {codigo}?"):
            self.gestor.eliminar_producto(codigo)
            messagebox.showinfo("Éxito", "Producto eliminado")
            self.actualizar_lista()
            self.entry_codigo_accion.delete(0, tk.END)
    
    def generar_reporte_completo(self):
        """Genera reporte de inventario completo"""
        archivo = self.gestor.generar_reporte_inventario_completo()
        self.mostrar_mensaje_reporte(f"✅ Reporte generado: {archivo}")
    
    def generar_reporte_bajo_stock(self):
        """Genera reporte de bajo stock"""
        archivo = self.gestor.generar_reporte_bajo_stock()
        self.mostrar_mensaje_reporte(f"✅ Reporte generado: {archivo}")
    
    def generar_reporte_vencer(self):
        """Genera reporte de próximos a vencer"""
        archivo = self.gestor.generar_reporte_proximos_vencer()
        self.mostrar_mensaje_reporte(f"✅ Reporte generado: {archivo}")
    
    def mostrar_mensaje_reporte(self, mensaje):
        """Muestra mensaje en el área de reportes"""
        self.text_mensajes.insert(tk.END, f"{mensaje}\n")
        self.text_mensajes.see(tk.END)
        messagebox.showinfo("Reporte Generado", mensaje)
    
    def abrir_carpeta_reportes(self):
        """Abre la carpeta de reportes en el explorador"""
        import platform
        import subprocess
        
        ruta = os.path.abspath('reportes')
        
        if platform.system() == 'Windows':
            os.startfile(ruta)
        elif platform.system() == 'Darwin':  # macOS
            subprocess.run(['open', ruta])
        else:  # Linux
            subprocess.run(['xdg-open', ruta])