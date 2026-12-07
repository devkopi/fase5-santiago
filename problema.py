# Problema 2: Gestión de menú de restaurante y cálculo de promociones

def calcular_precio_final(categoria, precio_base, categoria_objetivo, precio_umbral):
    """
    Aplica un 15% de descuento si el producto pertenece a la categoría objetivo
    y su precio base supera el umbral establecido.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > precio_umbral:
        descuento = precio_base * 0.15
        return precio_base - descuento
    else:
        return precio_base

def main():
    # Matriz de productos
    menu = [
        ["Hamburguesa Artesanal", "Platos Fuertes", 28000],
        ["Limonada de Coco", "Bebidas", 12000],
        ["Churrasco Importado", "Platos Fuertes", 45000],
        ["Tiramisú", "Postres", 15000],
        ["Salmón a la Parrilla", "Platos Fuertes", 42000],
        ["Jugo Natural en Agua", "Bebidas", 8000]
    ]

    # Parámetros de la promoción
    categoria_promocion = "Platos Fuertes"
    umbral_precio = 30000

    print("=== MENÚ DEL RESTAURANTE Y PROMOCIONES ===")
    print(f"Promoción activa: 15% de descuento en '{categoria_promocion}' mayores a ${umbral_precio:,.0f}\n")
    print(f"{'Producto':<25} | {'Precio Base':<15} | {'Precio Final':<15}")
    print("-" * 60)

    # Recorrido de la matriz mediante estructura de repetición
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base, categoria_promocion, umbral_precio)

        print(f"{nombre:<25} | ${precio_base:<14,.0f} | ${precio_final:<14,.0f}")

if __name__ == "__main__":
    main()