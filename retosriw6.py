# Parqueadero "RapidCar" — Tarifa escalonada

# se crea una funcion para el cierre
def mensaje_cierre():
    cierre = input("Si deseas consultar mas horas presiona ENTER \n en caso contrario para cerrar la app escribe (SALIR)").lower()
    if cierre == "salir":
        print("Gracias por usar nuestra app de consulta de horas 'RapiCar..'")
        return True # Devuélveme este valor al lugar donde me llamaron. Si escribes “salir”, devuelve True.Pero si presionas Enter, no devuelve nada y eso en Python equivale a None.
    return False # se hace al final. lo hacemos para que la función siempre devuelva algo predecible,sin importar qué haya escrito el cliente.

    
    

multa = print("Recuerda que si en dado caso,dejas tu vehiclo mas de las 5 horas permitidas se te generara una multa..")
valor_multa = print("La multa tiene un valor de $5.000")

while True:
    print()
    horas = int(input(" Ingrese la cantidad de horas que deseas consultar en el parqueadero: "))

    if horas < 0:
        print("❌ Error: número de horas inválido.")
    else:
        if horas <= 5:
            total = horas * 2000
            print(f"Total a pagar: ${total:,.0f}")
        else:
            total = (horas * 2000) + 5000  # multa fija
            print(f" Total a pagar: ${total:,.0f}")
            print("La multa tiene un valor de $5.000")
        if mensaje_cierre():
            break
    
