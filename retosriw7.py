# El sabor colombiano

menu = 12000
bebida = 3000

print("🍽️ Bienvenido a 'El Sabor Colombiano'")
print("El menú tiene un valor de $12.000")
print("Cada bebida cuesta $3.000")
print("Recuerda: si deseas cerrar la app, escribe (SALIR)\n")

while True:
    cantidad_menu = input("¿Cuantos menus deseas llevar?: ").lower()
    
    if cantidad_menu == "salir":
        print("Muchas gracias por visitar el sabor colombiano")
        break

    try:
        cantidad_menu = int(cantidad_menu)
        if cantidad_menu <=0:
            print("Ingresa un valor correcto...")
            continue
    except ValueError:
        print("Ingresa numeros o las palabras indicadas")
        continue

    cliente = input("Deseas agregar una bebida (SI/NO): ").lower()
    if cliente == "salir":
        print("Muchas gracias por visitar el sabor colombiano")
        break

    elif cliente in ["si", "s"]:
        bebidas = input("Cuantas bebidas deseas agregar?: ").lower()

        try:
            bebidas = int(bebidas)
            if bebidas <=0:
                print("La cantidad no puede ser negativa ni 0")
                continue
        except ValueError:
            print("Solo se pueden digitar numeros... ingresa un valor valido.")
            continue

        total_bebida_iva = ((menu * cantidad_menu) + (bebida * bebidas)) * 1.08
        print(f"Valor de su compra, + (IVA 8% INCLUIDO) ${total_bebida_iva:,.0f}")
        pregunta = input("Si deseas seguir comprando presiona (ENTER), de lo contrario escribe (SALIR): ")
        if pregunta == "salir":
            print("Muchas gracias por visitar el sabor colombiano")
            break

    elif cliente not in ["si","s","no","n"]:
        print("Ingresa una opcion valida,porfavor (SI/NO) o salir")
        continue

    elif cliente in ["no", "n"]:
       total_sin_bebida = (menu * cantidad_menu) * 1.08
       print(f"Valor total sin bebida, + (IVA 8% INCLUIDO) ${total_sin_bebida:,.0f}")
       pregunta = input("Si deseas seguir comprando presiona (ENTER), de lo contrario escribe (SALIR): ")
       if pregunta == "salir":
            print("Muchas gracias por visitar el sabor colombiano")
            break
       
