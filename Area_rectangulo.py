while True:
    base = float(input("Ingresa la base del rectangulo: "))
    altura = float(input("Ingresa la altura del rectangulo: "))
    if base <= 0 or altura <= 0:
        print("Error: los valores deben ser mayores que cero. Por favor, ingresa valores válidos.")
    else:
        area = base * altura
        print("El area del rectangulo es:", area)
        break