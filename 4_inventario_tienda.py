inventario = {
    "Manzanas": 2.50,
    "Leche": 1.80,
    "Pan": 1.20,
    "Queso": 4.00,
    "Café": 5.50,
}

print("Inventario de la tienda:")
for producto, precio in inventario.items():
    print(f"El producto {producto} cuesta ${precio}")
