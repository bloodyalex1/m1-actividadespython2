# Heladeria
while True:
   print("BIENVENIDO a nuestra Heladeria...")

   print("Recuerda que si en dado caso quieres abandonar nuestra app\n Ingresa la palabra (SALIR)")

   sabor = input("¿Que sabor de helado deseas llevar? (chocolate o vainilla): ").lower().strip()
   

   if sabor == "salir":
      print("Gracias por tu visita")
      break
   

   if sabor == "chocolate":
      precio = 4000
   elif sabor == "vainilla":
      precio = 3500
   else:
      print("Sabor no disponible...")
      continue

   topping = input("¿Deseas agregar un topping por $1.000? (si,no): ")
   
   if topping not in ("si", "si"):
      print("Ingresa las opciones que se te muestran")
      

   if topping in ("si", "si"):
      precio += 1000
      print(f"Totala a pagar por el helado de {sabor} con topping: ${precio}...")
      sabor = input("Deseas continuar presiona ENTER o Escribe SALIR..")
   else:
      print(f"Total a pagar por el helado de {sabor} sin topping: ${precio}...")
      sabor = input("Deseas continuar presiona ENTER o Escribe SALIR..")

