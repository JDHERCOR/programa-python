"""
Restaurante - Promoción de productos del menú.

Curso: Fundamentos de Programación (213022) - UNAD
Fase 5 - Evaluación Final POA
Problema 2: Aplicación de promoción en el menú

Formato de la matriz del menú:
    [Nombre del producto, Categoría, Precio base]

Regla de negocio:
    Se aplica un 15 % de descuento a los productos que pertenezcan a la
    categoría objetivo Y cuyo precio base sea mayor al umbral definido.
    En cualquier otro caso se mantiene el precio base.
"""

DESCUENTO = 0.15                       
CATEGORIA_OBJETIVO = "Platos fuertes"  
UMBRAL_PRECIO = 15000                  

def crear_menu():
    """Crea la matriz del menú con el formato
    [Nombre del producto, Categoría, Precio base].

    Retorna:
        list[list]: matriz con 7 productos de 4 categorías distintas.
    """
    return [
        ["Hamburguesa clásica", "Platos fuertes", 18000],
        ["Pizza personal", "Platos fuertes", 22000],
        ["Sándwich de pollo", "Platos fuertes", 14000],
        ["Lasaña", "Platos fuertes", 15000],
        ["Ensalada César", "Entradas", 16000],
        ["Limonada natural", "Bebidas", 6000],
        ["Brownie con helado", "Postres", 11000],
    ]


def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """Calcula el precio final de un producto.

    Aplica el descuento solo si la categoría es la objetivo Y el precio
    base es mayor al umbral. Si no, retorna el precio base sin cambios.

    Parámetros:
        categoria (str): categoría del producto.
        precio_base (float): precio base del producto.
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral (float): precio base mínimo (estricto) para la promoción.

    Retorna:
        float: precio final del producto.
    """
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral:
        return precio_base * (1 - DESCUENTO)
    return precio_base


def formatear_pesos(valor):
    """Retorna un valor numérico con formato de pesos, p. ej. $15,300."""
    return f"${valor:,.0f}"


def mostrar_informe(menu):
    """Imprime el informe del menú con precio base, precio final y promoción.

    Parámetros:
        menu (list[list]): matriz del menú.
    """
    print("=" * 78)
    print("          RESTAURANTE - INFORME DE PROMOCIÓN DEL MENÚ")
    print("=" * 78)
    print(f"Promoción: {int(DESCUENTO * 100)} % de descuento en '{CATEGORIA_OBJETIVO}' "
          f"con precio base mayor a {formatear_pesos(UMBRAL_PRECIO)}")
    print("-" * 78)
    print(f"{'Producto':<24}{'Categoría':<18}{'Precio base':>13}{'Precio final':>14}{'Promo':>7}")
    print("-" * 78)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(categoria, precio_base,
                                             CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
        promo = "Sí" if precio_final < precio_base else "No"

        print(f"{nombre:<24}{categoria:<18}"
              f"{formatear_pesos(precio_base):>13}{formatear_pesos(precio_final):>14}{promo:>7}")

    print("=" * 78)


def main():
    """Crea el menú y muestra el informe de precios."""
    menu = crear_menu()
    mostrar_informe(menu)


if __name__ == "__main__":
    main()