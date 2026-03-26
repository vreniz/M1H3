"""
Módulo de servicios del inventario.
Contiene operaciones CRUD y estadísticas.
"""


def agregar_producto(inventario, nombre, precio, cantidad):
    """Agrega un producto o actualiza si ya existe."""
    nombre = nombre.strip().lower()

    for p in inventario:
        if p["nombre"].lower() == nombre:
            # Si ya existe → actualiza
            p["cantidad"] += cantidad
            p["precio"] = precio
            print("🔄 Producto existente actualizado.")
            return

    # Si no existe → lo crea
    inventario.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})
    print("✅ Producto agregado correctamente.")


def mostrar_inventario(inventario):
    """Muestra todos los productos."""
    if not inventario:
        print("Inventario vacío.")
        return

    for p in inventario:
        print(f"{p['nombre']} | Precio: {p['precio']} | Cantidad: {p['cantidad']}")


def buscar_producto(inventario, nombre):
    """Busca un producto por nombre."""
    for p in inventario:
        if p["nombre"].lower() == nombre.lower():
            return p
    return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """Actualiza precio y/o cantidad de un producto."""
    producto = buscar_producto(inventario, nombre)

    if producto:
        if nuevo_precio is not None:
            producto["precio"] = nuevo_precio
        if nueva_cantidad is not None:
            producto["cantidad"] = nueva_cantidad
        print("Producto actualizado.")
    else:
        print("Producto no encontrado.")


def eliminar_producto(inventario, nombre):
    """Elimina un producto del inventario."""
    producto = buscar_producto(inventario, nombre)

    if producto:
        inventario.remove(producto)
        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")


def calcular_estadisticas(inventario):
    """Calcula estadísticas del inventario."""
    if not inventario:
        return None

    unidades_totales = sum(p["cantidad"] for p in inventario)
    valor_total = sum(p["precio"] * p["cantidad"] for p in inventario)

    producto_mas_caro = max(inventario, key=lambda p: p["precio"])
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])

    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": (producto_mas_caro["nombre"], producto_mas_caro["precio"]),
        "producto_mayor_stock": (
            producto_mayor_stock["nombre"],
            producto_mayor_stock["cantidad"],
        ),
    }
