añoActual = input("¡Hola! Introduce el año actual: ")

if añoActual.isnumeric():
    añoActual = int(añoActual)
else:
    print("Introduce un dato numérico")


añoCualquiera = input("Introduce un año cualquiera: ")

if añoCualquiera.isnumeric():
    añoCualquiera = int(añoCualquiera)
else:
    print("Introduce un dato numérico")


if añoActual == añoCualquiera:
    print("Has ingresado dos veces el mismo año")

elif añoCualquiera < añoActual:
    cuantoQueda = añoActual - añoCualquiera

    if cuantoQueda == 1:
        print("Ha pasado solo un año desde", añoCualquiera)
    else:
        print("Han pasado", cuantoQueda, "años desde", añoCualquiera, "hasta", añoActual)

elif añoCualquiera > añoActual:
    cuantoQueda = añoCualquiera - añoActual

    if cuantoQueda == 1:
        print("Falta solo un año para llegar a", añoCualquiera)
    else:
        print("Faltan", cuantoQueda, "años para llegar a", añoCualquiera)