saldo=5.00
contador=0
op=0
while saldo>0 and op!=4:
    print("NO HAY POLLO :(")
    print("MAQUINA DE SNACKS")
    print("Tu saldo actual es: Bs.",saldo)
    print("Elija un producto:")
    print("1. Papas Bs.1.50")
    print("2. Chocolate Bs.2.00")
    print("3. Refresco Bs.2.50")
    print("4. Salir")
    op=int(input("Ingrese una opcion: "))
    match op:
        case 1:
            costo=1.50
            if saldo>=costo:
                saldo=saldo-costo
                contador=contador+1
                print("Has comprado Papas")
            else:
                print("Saldo insuficiente")
        case 2:
            costo=2.00
            if saldo>=costo:
                saldo=saldo-costo
                contador=contador+1
                print("Has comprado Chocolate")
            else:
                print("Saldo insuficiente")
        case 3:
            costo=2.50
            if saldo>=costo:
                saldo=saldo-costo
                contador=contador+1
                print("Has comprado Refresco")
            else:
                print("Saldo insuficiente")
        case 4:
            print("Gracias por su compra")
        case _:
            print("No existe la opcion")
    if saldo<=0:
        print("NO MONEY REY")
print("Total de productos comprados:",contador)
print("Saldo final: Bs.",saldo)