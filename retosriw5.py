# Librería "El Saber" — Descuento estudiante + cupón
cupon = "LIBRO10"
precio_libro = 25000

print("Bienvenido a la Libreria 'El saber'")
print("Recuerda si en dado caso quieres cerrar la app escribe (SALIR")

def preguntar_salida():
    cierre = input("Deseas seguir comprando presiona (ENTER), si deseas salir escribe (SALIR): ").lower()
    if cierre == "salir":
        print("Gracias por usar la app LIBRERIA 'el saber'")
        return True
    return False

while True:
    es_estudiante = input("¿Eres estudiante? (sí/no): ").lower()
    if es_estudiante == "salir":
        print("Gracias por usar tu app Libreria 'El saber'")
        break

    if es_estudiante in ("si", "s"):
        # Aplica descuento del 15%
        precio_desc = precio_libro * 0.85
        cupon = input("¿Tienes cupón? (ingresa el código o presiona Enter): ")

        if cupon == "LIBRO10":
            precio_desc *= 0.90  # 10% adicional sobre el valor ya descontado
            print(" Descuento de estudiante + cupón aplicado.")
            print(f"Total a pagar ${precio_desc:,.0f}")
            if preguntar_salida():
                break

        elif cupon != "":
            print(" Cupón no válido. Solo se aplicó el descuento de estudiante.")
        else:
            print("Descuento de estudiante aplicado.")
            print(f"Total a pagar ${precio_desc:,.0f}")
            if preguntar_salida():
                break


    elif es_estudiante in ("no", "n"):
        print(" No aplica descuento. Total a pagar: $25.000")
        if preguntar_salida():
            break
    else:
        print(" Respuesta inválida. Por favor escribe 'sí' o 'no'.")
