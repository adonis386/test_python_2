calificaciones = [85, 92, 78, 90, 88]

suma = 0
for nota in calificaciones:
    suma += nota

promedio = suma / len(calificaciones)
print(f"Calificaciones: {calificaciones}")
print(f"Suma total: {suma}")
print(f"Promedio final: {promedio}")
