nombres = ["Ana", "Bruno", "Carmen", "David", "Elena", "Fernando"]

nombre_buscado = input("Ingresa un nombre para buscar: ")

encontrado = False
for nombre in nombres:
    if nombre.lower() == nombre_buscado.strip().lower():
        encontrado = True
        break

if encontrado:
    print(f"¡Sí! '{nombre_buscado.strip()}' está en la lista.")
else:
    print(f"No, '{nombre_buscado.strip()}' no está en la lista.")
print(f"Lista de nombres: {nombres}")
