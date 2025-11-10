# Empresa "TECNOPLUS"
import colorama;
from colorama import Fore as c_fore;#Para color de texto

#Importante: tienes que iniciarlo antes de usar.
colorama.init()

print("Recuerda que puedes escribir en cualquier momento (SALIR),para finalizar la app ")

while True: #Sirve para que todo el ciclo de while true sea verdad.
    usuario_nota1 = input("Ingresa la nota tecnica entre el rango de (0.0 a 5.0): ")
    if usuario_nota1 == "salir":
        print("Muchas gracias por usar la app de TecnoPlus...")
        break  # Se usa el break para que la persona si en ves de ingresar el valor, ingresa salir este cierre la app / salir del ciclo

    usuario_nota2 = input("Ingresa la nota logica: ")
    if usuario_nota2 == "salir":
        print("Muchas gracias por usar la app de TecnoPlus...")
        break # SE usa el break para que la persona si en ves de ingresar el valor, cingresa salir este cierre la app / Salir del ciclo

    try: # Sirve para que el programa no se rompa por un error,este salta al valuerror
       nota_tecnica = float(usuario_nota1)
       nota_logica = float(usuario_nota2)
    except ValueError:
        print("Ingresa Solo numeros validos...")
        continue # Sirve para saltar al siguiente ciclo in ejecutar lo que es en su rango

    if not (0 <= nota_tecnica <= 5) or not (0 <= nota_logica <= 5):
        print(c_fore.RED + "Las notas deben de estar entre 0.0 a 5.0")
        error = input(c_fore.WHITE + "Presiona ENTER si deseas continuar O en dado caso SALIR: ")
        if error == "salir":
            print("As abandonado nuestro sistema...")
            break
        else:
            print("continuemos")
            continue # Sirve para saltar al siguiente ciclo sin ejecutar lo que esta debajo
    
    resultado = (nota_tecnica * 0.7) + (nota_logica * 0.3)

    print(f"Tu nota final es: {resultado}")

    if resultado >= 3:
        print(" Estado:FEliCITACIONES APROBASTE....")
        input("Presiona ENTER si deseas continuar O en dado caso SALIR: ")
    elif resultado >= 2:
        print("Estado: Esta en revision...")
    else:
        print("Estado:REPROBASTE")