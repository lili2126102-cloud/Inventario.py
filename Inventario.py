# 1. Creación de la colección (Inicia con datos para que no esté vacío)
#inventario = {
#    "Dragon Ball Sparking Zero": {"precio": 69.99, "stock": 10},
#    "Counter-Strike 2": {"precio": 0.0, "stock": 50},
#    "Elden Ring": {"precio": 59.99, "stock": 5},
#    "FIFA 24": {"precio": 45.0, "stock": 12}
#}
# 1.2 Creación de la colección (Tambien puede estar vacia porque al momento de agregar un producto se va a llenar)
inventario = {}

def gestionar_inventario():
    while True:
        print("\n" + "="*30)
        print(" SISTEMA DE INVENTARIO ")
        print("="*30)
        print("1. Registrar nuevo producto")
        print("2. Ver stock actual")
        print("3. Actualizar stock (Operación)")
        print("4. Eliminar producto")
        print("5. Salir")
        
        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre del juego: ")
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad inicial: "))
            inventario[nombre] = {"precio": precio, "stock": cantidad}
            print(f"👍 {nombre} añadido con éxito.")

        elif opcion == "2":
            print("\nLISTADO DE PRODUCTOS:")
            for juego, datos in inventario.items():
                print(f"🎮 {juego.ljust(15)} | Precio: ${datos['precio']} | Stock: {datos['stock']}")

        elif opcion == "3":
            nombre = input("¿A qué juego quieres sumarle stock?: ")
            if nombre in inventario:
                extra = int(input("¿Cuántas unidades llegaron?: "))
                inventario[nombre]["stock"] += extra
                print(f"😁 Nuevo stock de {nombre}: {inventario[nombre]['stock']}")
            else:
                print("👎 No registrado.")

        elif opcion == "4":
            nombre = input("Nombre a retirar: ")
            if inventario.pop(nombre, None):
                print(f"🗑️ {nombre} eliminado.")
            else:
                print("👎 No encontrado.")

        elif opcion == "5":
            break

if __name__ == "__main__":
    gestionar_inventario()