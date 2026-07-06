def agregar_producto(inventario: list) -> None:
    """Da de alta un producto nuevo o suma cantidad si ya existe en la lista."""
    print("\n-- Registrar Producto --")
    nombre: str = input("Escribe el nombre del producto: ").strip()

    # El nombre no puede quedar en blanco
    if not nombre:
        print("Debes escribir un nombre, no puede quedar vacío.")
        return

    # Validar que la cantidad sea un entero positivo
    while True:
        try:
            cantidad: int = int(input("¿Cuántas unidades vas a agregar?: "))
            if cantidad > 0:
                break
            else:
                print(" La cantidad tiene que ser mayor a 0.")
        except ValueError:
            print(" Eso no es un número entero válido.")

    # Revisar si el producto ya está registrado
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[1] += cantidad
            print(f"Se actualizó '{producto[0]}'. Ahora cuenta con {producto[1]} unidades.")
            return

    # Si no estaba registrado, se agrega como nuevo
    inventario.append([nombre, cantidad])
    print(f"Se registró '{nombre}' con {cantidad} unidades.")


def mostrar_inventario(inventario: list) -> None:
    """Imprime la lista completa de productos registrados."""
    print("\n-- LISTADO DE INVENTARIO --")

    if not inventario:
        print("Todavía no hay productos registrados.")
        return

    print(f"{'Producto':<25} | {'Cantidad':>8}")
    print("-" * 25 + "-+-" + "-" * 8)

    for producto in inventario:
        print(f"{producto[0]:<25} | {producto[1]:>8}")

    print("-" * 36)
    print(f"Cantidad de productos distintos: {len(inventario)}")


def vender_producto(inventario: list) -> None:
    """Descuenta una unidad de un producto, quitándolo si se agota el stock."""
    print("\n-- Registrar Venta --")

    if not inventario:
        print("No hay productos registrados para vender.")
        return

    nombre: str = input("¿Qué producto vendiste?: ").strip()

    # Buscar el producto solicitado
    for i, producto in enumerate(inventario):
        if producto[0].lower() == nombre.lower():
            if producto[1] > 1:
                producto[1] -= 1
                print(f"Venta registrada. Quedan {producto[1]} unidades de '{producto[0]}'.")
            else:
                # Se agotó: se vende y se quita del inventario
                inventario.pop(i)
                print(f" Venta registrada. '{nombre}' se eliminó del inventario (sin stock).")
            return

    print(f"No se encontró '{nombre}' en el inventario.")


def mostrar_menu() -> None:
    """Despliega las opciones disponibles del sistema."""
    print("         CONTROL DE INVENTARIO")
    print("1. Registrar producto")
    print("2. Ver inventario")
    print("3. Registrar venta")
    print("4. Salir")

def main() -> None:
    """Función principal que controla el flujo del programa."""

    # Inventario representado como lista de listas: [[nombre, cantidad], ...]
    inventario: list = []

    print("   SISTEMA DE CONTROL DE INVENTARIO     ")
    print("_______________________________________________")

    # El ciclo se mantiene activo hasta que se elija la opción de salir
    while True:
        mostrar_menu()

        # Validar que la opción elegida sea un número entero
        try:
            opcion: int = int(input("Selecciona una opción (1-4): "))
        except ValueError:
            print("Debes ingresar un número del 1 al 4.")
            continue

        if opcion == 1:
            agregar_producto(inventario)

        elif opcion == 2:
            mostrar_inventario(inventario)

        elif opcion == 3:
            vender_producto(inventario)

        elif opcion == 4:
            print("\n¡Nos vemos! Gracias por usar el sistema de inventario.")
            break

        else:
            print("Opción inválida. Selecciona un número del 1 al 4.")


# Punto de entrada del programa
if __name__ == "__main__":
    main()