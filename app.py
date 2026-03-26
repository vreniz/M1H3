from servicios import *
from archivos import *


def menu():
    inventario = []
    csv_cargado = False

    while True:
        print("\n--- INVENTARIO ---")
        print("1. Agregar")
        print("2. Mostrar")
        print("3. Buscar")
        print("4. Actualizar")
        print("5. Eliminar")
        print("6. Estadísticas")
        print("7. Guardar CSV")
        print("8. Cargar CSV")
        print("9. Salir")

        try:
            opcion = int(input("Seleccione opción: "))
        except:
            print("Opción inválida.")
            continue

        if opcion == 1:
            try:
                nombre = input("Nombre: ").strip()
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                if precio < 0 or cantidad < 0:
                    raise ValueError
                agregar_producto(inventario, nombre, precio, cantidad)
            except:
                print("Datos inválidos.")

        elif opcion == 2:
            mostrar_inventario(inventario)

        elif opcion == 3:
            nombre = input("Buscar: ")
            print(buscar_producto(inventario, nombre) or "No encontrado")

        elif opcion == 4:
            nombre = input("Producto: ")
            try:
                precio = input("Nuevo precio (enter para omitir): ")
                cantidad = input("Nueva cantidad (enter para omitir): ")

                actualizar_producto(
                    inventario,
                    nombre,
                    float(precio) if precio else None,
                    int(cantidad) if cantidad else None,
                )
            except:
                print("Error en datos.")

        elif opcion == 5:
            eliminar_producto(inventario, input("Nombre del producto a eliminar: "))

        elif opcion == 6:
            stats = calcular_estadisticas(inventario)
            if stats:
                # print(stats)
                print("\n📊 --- ESTADÍSTICAS DEL INVENTARIO ---")
                print(f"🧮 Unidades totales: {stats['unidades_totales']}")
                print(f"💰 Valor total: ${stats['valor_total']:.2f}")
                print(
                    f"🏆 Producto más caro: {stats['producto_mas_caro'][0]} (${stats['producto_mas_caro'][1]})"
                )
                print(
                    f"📦 Mayor stock: {stats['producto_mayor_stock'][0]} ({stats['producto_mayor_stock'][1]} unidades)"
                )
            else:
                print("Inventario vacío.")

        elif opcion == 7:
            guardar_csv(inventario, "inventario.csv")

        elif opcion == 8:
            nuevos = cargar_csv("inventario.csv")
            if nuevos:
                decision = input("¿Sobrescribir? (S/N): ").upper()

                if decision == "S":
                    inventario = nuevos
                    print("Inventario reemplazado.")
                else:
                    # fusión
                    if csv_cargado:
                        print(
                            "⚠️ El CSV ya fue fusionado anteriormente. Evitando duplicados."
                        )
                    else:
                        for n in nuevos:
                            existente = buscar_producto(inventario, n["nombre"])
                            if existente:
                                existente["cantidad"] += n["cantidad"]
                                existente["precio"] = n["precio"]
                            else:
                                inventario.append(n)

                    print("Inventario fusionado.")

        elif opcion == 9:
            print("Adiós!!!")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    menu()
