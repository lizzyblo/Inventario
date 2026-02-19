# funciones

def validar_entrada_numerica(mensaje):
    """Valida que la entrada sea un número positivo para evitar errores"""
    while True:
        try:
            valor = float(input(mensaje))
            if valor < 0:
                print("Error: El valor no puede ser negativo")
                continue
            return valor
        except ValueError:
            print("Error: Por favor, ingrese un número válido")

def calcular_precio_recursivo(precio, cantidad):
    """Implementación de función recursiva para cálculo de descuento por volumen"""
    if cantidad <= 30:
        return precio
    else:
        # Aplicamos un pequeño descuento del 5% si lleva más de 5 unidades
        return precio * 0.05

def procesar_salida_stock(inventario, nombre_producto):
    """Busca el producto y gestiona la salida de datos de stock"""
    for producto in inventario:
        if producto["nombre"].lower() == nombre_producto.lower():
            unidades = int(validar_entrada_numerica(f"Unidades a retirar de '{producto['nombre']}': "))
            
            if unidades > producto["stock"]:
                print(f"⚠️ Error: Stock insuficiente. Solo quedan {producto['stock']} unidades.")
            else:
                producto["stock"] -= unidades
                # Formateo de salida con f-strings
                print(f"✅ Salida exitosa. Nuevo stock de {producto['nombre']}: {producto['stock']} unidades.")
            return True
    return False

def mostrar_menu():
    """Muestra las opciones del sistema de gestión[cite: 13]."""
    print("\n--- SISTEMA DE GESTIÓN DE DATOS ---")
    print("1. Agregar Producto (Entrada)")
    print("2. Registrar Salida de Stock (Salida)")
    print("3. Mostrar Inventario Actual")
    print("4. Buscar Producto")
    print("5. Salir")