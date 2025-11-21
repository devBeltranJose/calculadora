# calculadora_mejorada.py
# Calculadora básica con mejor interfaz CLI

print("\n==============================")
print("      CALCULADORA SIMPLE     ")
print("==============================\n")

# Pedir números con validación básica
try:
    numero_1 = float(input("👉 Ingresa el primer número: "))
    numero_2 = float(input("👉 Ingresa el segundo número: "))
except ValueError:
    print("\n❌ Error: Debes ingresar solo números.")
    exit()

print("\nSeleccione una operación:")
print("  1) Suma (+)")
print("  2) Resta (-)")
print("  3) Multiplicación (*)")
print("  4) División (/)\n")

operacion = input("➡️  Elige una opción (1-4): ")

print("\n------------------------------")

# Lógica de operaciones
if operacion == '1' or operacion == '+':
    resultado = numero_1 + numero_2
    print(f" Resultado: {numero_1} + {numero_2} = {resultado}")

elif operacion == '2' or operacion == '-':
    resultado = numero_1 - numero_2
    print(f" Resultado: {numero_1} - {numero_2} = {resultado}")

elif operacion == '3' or operacion == '*':
    resultado = numero_1 * numero_2
    print(f" Resultado: {numero_1} * {numero_2} = {resultado}")

elif operacion == '4' or operacion == '/':
    if numero_2 == 0:
        print(" ❌ Error: No se puede dividir por cero.")
    else:
        resultado = numero_1 / numero_2
        print(f" Resultado: {numero_1} / {numero_2} = {resultado}")

else:
    print("❌ Opción inválida. Debes escoger 1, 2, 3 o 4.")

print("------------------------------")
print(" Gracias por usar la calculadora! ")
print("==============================\n")
