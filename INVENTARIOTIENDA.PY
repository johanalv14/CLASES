class InventarioTienda:
    def __init__(self, nombre_tienda):
        self.nombre_tienda = nombre_tienda
        self.productos = []  # lista vacía al inicio

    def agregar_producto(self, nombre, precio, cantidad):
        if precio <= 0 or cantidad <= 0:
            print("❌ El precio y la cantidad deben ser positivos.")
            return
        self.productos.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
        print(f"✅ Producto '{nombre}' agregado con éxito.")

    def vender_producto(self, nombre, cantidad):
        for producto in self.productos:
            if producto["nombre"].lower() == nombre.lower():
                if cantidad <= 0:
                    print("❌ La cantidad debe ser positiva.")
                    return
                if producto["cantidad"] >= cantidad:
                    producto["cantidad"] -= cantidad
                    print(f"✅ Venta realizada: {cantidad} unidades de '{nombre}'.")
                    return
                else:
                    print("❌ No hay suficiente stock disponible.")
                    return
        print("❌ Producto no encontrado en el inventario.")

    def mostrar_inventario(self):
        if not self.productos:
            print("📦 El inventario está vacío.")
        else:
            print(f"\n📋 Inventario de {self.nombre_tienda}:")
            for p in self.productos:
                print(f"- {p['nombre']} | Precio: ${p['precio']} | Cantidad: {p['cantidad']}")

    def producto_mas_caro(self):
        if not self.productos:
            print("📦 No hay productos en el inventario.")
            return
        producto_caro = max(self.productos, key=lambda x: x["precio"])
        print(f"💰 El producto más caro es '{producto_caro['nombre']}' con precio de ${producto_caro['precio']}.")


#Programa principal#
def menu():
    tienda = InventarioTienda("Mi Tienda")

    while True:
        print("\n--- Menú de Inventario ---")
        print("1. Agregar producto")
        print("2. Vender producto")
        print("3. Ver inventario")
        print("4. Consultar producto más caro")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ")
            try:
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                tienda.agregar_producto(nombre, precio, cantidad)
            except ValueError:
                print("❌ Error: Ingresa valores numéricos válidos para precio y cantidad.")

        elif opcion == "2":
            nombre = input("Nombre del producto a vender: ")
            try:
                cantidad = int(input("Cantidad a vender: "))
                tienda.vender_producto(nombre, cantidad)
            except ValueError:
                print("❌ Error: Ingresa un número válido para la cantidad.")

        elif opcion == "3":
            tienda.mostrar_inventario()

        elif opcion == "4":
            tienda.producto_mas_caro()

        elif opcion == "5":
            print("👋 Saliendo de la tienda...")
            break

        else:
            print("❌ Opción no válida, intenta de nuevo.")


# Ejecutar el programa#
if __name__ == "__main__":
    menu()
