
opcion1 = input("Estas conduciendo por una carretera solitaria y oscura, de repente el motor de tu coche se descompone, que decides hacer? Quedarse en el coche o irse al refugio de montaña?: ")

if opcion1 == "coche":
    print("Te quedas en el coche")
    print("Que haces?")
    opcion2 = input("Intentar encender el coche o llamar a emergencias?")
    
    if opcion2 == "encender coche":
        print("Intentaste encender el coche y empieza a botar fuego, tienes que apagarlo")
        print("Que haces?")
        opcion3 = input("Usar el extintor del maletero o tu botella de agua?")
        
        if opcion3 == "extintor":
            print("vas al maletero pero no encuentras las llaves")
        elif opcion3 == "botella":
            print("Logras apagar el fuego pero ahora tienes sed")
        else:
            print("No hiciste nada, el carro se incendio")
            
    elif opcion2 == "llamar a emergencias":
        print("Llamas a emergencias y te piden tu ubicacion")
        print("No sabes la ubicacion, que haces?")
        opcion3 = input("Buscar un punto de interes cercano o escuchar la ruta sugerida por emergencias?")
        
        if opcion3 == "punto de interes":
            print("Sigues la carretera a pie y encuentras una gasolinera")
        elif opcion3 == "ruta sugerida":
            print("Emergencias te indica que vayas hacia el camino que lleva al bosque")
        else:
         print("No hiciste nada y emergencias colgo la llamada")
        
        
    