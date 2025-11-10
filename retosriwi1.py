# Precio pan

precio_pan = 300

# Solicitar cantidad

while True:
# Validar cantidad
    print("Si en dado caso deseas salir,del programa, escribre (SALIR)")
    cantidad = input("¿Cuantos panes deseas llevar?").lower()

    if cantidad =="salir":
        print("Gracias por usar nuestra app de calculo y valor")
        break
    else:
        print("Continuemos...")
        
    try:
        cantidad = int(cantidad)
    except ValueError:
        print("Ingresa un numero")
    

    if cantidad <0:
        print("Opcion no valida,ingresa una opcion valida")
    else:
        print("continuemos")
    

# Calcular total

        total = cantidad * precio_pan

# Aplicar descuento

    if cantidad >=50:
        descuento = 0.20
    elif cantidad >=20:
        descuento = 0.10
    else:
        descuento = 0

# Mostrar resultados

    print(f"Cantidad de panes: {cantidad}")
    print(f"Precio unitario: {precio_pan}")
    print(f"Descuento aplicado: {int(descuento * 100)}%")
    print(f"Total a pagar: {total}")
