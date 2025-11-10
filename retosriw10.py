# Club noche estelar

while True:
    solicitar_edad = int(input("¿Que edad tienes?"))

    if solicitar_edad <0:
        print("Error:Ingresa una edad valida...")
    elif solicitar_edad >=18:
        documento = input("Tienes el documento contigo, (si/no)")

        if documento in ["si","s"]:
            print("Muchas gracias,puedes ingresar")
        else:
            print("No puedes ingresar,sin tu documento...")

    elif solicitar_edad <=18:
        print("Entrada denegada...")
