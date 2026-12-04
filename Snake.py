#Menu del juego snake
print("¡Bienvenido a Snake!")
jugar_salir=input("Jugar/Salir ")
jugarSalir=jugar_salir.lower()

#Menu de jugar/salir y seleccion de dificultad
if jugarSalir=="jugar":
    print("Seleccione la dificultad")
    dificultad=input("Facil/Medio/Dificil: ")
    dificultadpeque=dificultad.lower()
    if dificultadpeque=="facil" or "medio" or "dificil":
        print("A seleccionado dificultad: ",dificultadpeque)
        print("Comenzado juego...")
else:
    print("Saliendo del juego....")


#Teclas con las que se movera la serpiente
controles="4".lower #Izquierda(4), derecha(6), arriba(8), abajo(2), Ir al menu(5)
while controles!="5":
    controles=input("Izquierda(4), derecha(6), arriba(8), abajo(2), Volver al menu(5): ")
    if controles=="4":
        print("Se mueve a la izquierda")
    elif controles=="6":
        print("Se mueve a la derecha")
    elif controles=="8":
        print("Se mueve a arriba")
    elif controles=="2":
        print("Se mueve a abajo")
    else:
        print("No se encontro movimiento")
print("Volviendo al menu...")


#El putaje sumara en 1 cuando la cabeza de la serpiente toque la manzana
score=0
punto=1
print("La cabeza de la serpiente tocara: ")
cabeza=input("Manzana, Muro, Cola: ".lower())
while cabeza== "manzana" :
#El puntaje ira sumando en 1 cuando la cabeza toque la manzana
    score+=punto
    print("Puntos: ",score)
    print("La cabeza de la serpiente tocara: ")
    cabeza=input("Manzana, Muro, Cola: ".lower())

#En esta parte cuando la cabeza de la serpiente toca el muro o con su cola perdera la partida
if cabeza=="muro":
    print("GAME OVER, chocaste con un muro")
elif cabeza=="cola":
    print("GAME OVER, chocaste con tu cola")
else:
    print("Escriba las palabras solicitadas o escriba bien las palabras")