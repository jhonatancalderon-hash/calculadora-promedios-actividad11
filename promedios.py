print("=== CALCULADORA DE PROMEDIOS ===")

nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

promedio = (nota1 + nota2 + nota3) / 3

print("\n--- RESULTADO ---")
print(f"El promedio del estudiante es: {promedio:.2f}")

if promedio >= 51:
    print("Estado: APROBADO")
else:
    print("Estado: REPROBADO")