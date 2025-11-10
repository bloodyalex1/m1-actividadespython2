# Supermercado "AhorroMax"
print("#"*55)
print("Bienvendio a AhooroMax, tu supermercado del Ahorro")
print("#"*55)
print("Recuerda que en cualquier momento puede salir de la app escribiendo (SALIR)")
print("Tambien ten encuenta que si compras 10 unidades tienes un descuento del 5%")
print("Y si en dado caso quieres comprar 30 unidades tienes un descuento del 15%")

while True:
    cantidad_input = input("Ingresa la candidad que deseas llevar.\n Recuerda que tenemos un descuento si llevas 10 (5%).\n Por la cantidad de 30(15%).\n ¿Cuanta cantidad deseas llevar?").lower()

    if cantidad_input == "salir":
        print("Gracias por visitar nuestra tienda,vuelve pronto...")
        break
    
    try:
        cantidad = int(cantidad_input)
    except ValueError:
        print("Ingresa un numero valido")
        continue

    if cantidad == 0:
        print("La cantidad debe ser mayor a 0")
        continue

    precio_unitario = 2000
    subtotal = cantidad * precio_unitario

    if cantidad >= 30:
        descuento = subtotal * 0.15
    elif cantidad >=10:
        descuento = subtotal * 0.05
    else:
        descuento = 0

    total_con_descuento = subtotal - descuento

    if total_con_descuento <50000:
        total_con_descuento += 50000
        print("Se agrego un costo de envio de $5.000")



    print(f"Subtotal {subtotal:,.0f}")
    print(f"descuento {descuento:,.0f}")
    print(f"total final: {total_con_descuento:,.0f}")
