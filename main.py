# main
import Inventario.funciones as fn

inventario = [] # Lista para almacenar diccionarios

def ejecutar_sistema():
    while True:
        fn.mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            categoria = input("Categoría: ")
            precio_base = fn.validar_entrada_numerica("Precio unitario: ")
            stock = int(fn.validar_entrada_numerica("Cantidad inicial de stock: "))
            
            precio_final = fn.calcular_precio_recursivo(precio_base, stock)
            
            producto = {
                "nombre": nombre, 
                "categoria": categoria, 
                "precio": precio_final, 
                "stock": stock
            }
            inventario.append(producto)
            print(f"-> Producto '{nombre}' registrado con éxito.")

        elif opcion == "2":
            # Registrar salida de stock
            if not inventario:
                print("El inventario está vacío.")
                continue
            
            nombre_a_retirar = input("Ingrese el nombre del producto para retirar stock: ")
            if not fn.procesar_salida_stock(inventario, nombre_a_retirar):
                print("Producto no encontrado.")

        elif opcion == "3":
            print("\n--- INVENTARIO ACTUAL ---")
            for p in inventario:
                print(f"ITEM: {p['nombre']:15} | STOCK: {p['stock']:5} | PRECIO: ${p['precio']:.2f}")

        elif opcion == "4":
            busqueda = input("Nombre a buscar: ")
            for p in inventario:
                if p["nombre"].lower() == busqueda.lower():
                    print(f"Encontrado: {p}")
                    break
            else:
                print("No se encontró el producto.")

        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    ejecutar_sistema()