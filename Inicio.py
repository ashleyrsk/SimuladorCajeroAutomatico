Saldo_inicial = 1000

Operaciones = float(input("¿Cuantas operaciones desea realizar"))
i = 0

while (Saldo_inicial > i ):
    print("Menu: ")
    print ("1-->Consultar saldo")
    print ("2-->Retirar dinero")
    print ("3-->Depositar dinero")
    print ("0-->salir del cajero")

    Elegir_opcion = int(input("Elija una opcion"))
    if Elegir_opcion == 1:
        print(f"Su saldo actual es: {Saldo_inicial}")
    elif Elegir_opcion == 2:
        while True :
            Retirar_dinero = float(input("Ingresa monto a retirar"))
            if Retirar_dinero > Saldo_inicial :
                print("Fondos Insuficientes")
            elif Retirar_dinero < 0 :
                print ("Intente de nuevo")
            elif Retirar_dinero > 0 and Retirar_dinero <= Saldo_inicial:
                print (f"su dinero fue permitido,su nuevo saldo es:{Saldo_inicial - Retirar_dinero}")
        break 
    elif Elegir_opcion == 3 :
        while True :
            Depositar_dinero = float(input("Ingresa el monto a depositar"))
            if Depositar_dinero<= 0:
                print ("Ingrese nuevamente el monto")
            elif Depositar_dinero > 0:
                print (f" Su nuevo saldo es de : {Depositar_dinero + Saldo_inicial}")
        break
    if Elegir_opcion == 0:
        print("gracias por usar nuestros cajero")
        break
    else:
        print("opcion erroena, elige de nuevo")

i+=1


            
