"""
Archivo principal para ejecutar el sistema
"""

import tkinter as tk
from interfaz import InterfazInventario

def main():
    """Función principal"""
    root = tk.Tk()
    app = InterfazInventario(root)
    root.mainloop()

if __name__ == "__main__":
    main()