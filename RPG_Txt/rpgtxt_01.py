"""Un juego RPG basado en Texto en Terminal
con algunos toques haciendo alucion a la cultura Mexicana
Un "Dungeons and Tacos" :p"""

import subprocess, random
#Algunas variables booleanas globales
run = True
menu = True
juego= False
reglas = False
key = False 
pelea = False
standing = True

#i = 0

Vida = 50
VidMax = Vida
Atk = 4
pot = 1
elix = 0
oro = 0
x=0
y=0

        #  x = 0      x = 1     x = 2       x = 3      x = 4      x = 5       x = 6
mapa = [["llanura", "llanura", "llanura", "llanura",  "bosque",  "montaña", "cueva"],   # y = 0
        ["bosque",  "bosque",  "bosque",  "bosque",   "bosque",  "colina",   "montaña"], # y = 1
        ["bosque",  "campo",   "puente",  "llanura",  "colina",  "bosque",   "colina"],  # y = 2
        ["llanura", "campaña", "pueblo",  "alcaldia", "llanura", "colina",   "montaña"], # y = 3
        ["llanura", "campo",   "campo",   "llanura",  "colina",  "montaña",  "montaña"]  # y = 4      
        ]

y_len = len(mapa)-1
x_len = len(mapa[0])-1

biomas={
    "llanura" : {
        "t" : "LLANURA",
        "e" : True},
    "bosque" : {
        "t" : "MADERA",
        "e" : True},
    "campo" : {
        "t" : "CAMPO",
        "e" : False},
    "puente" : {
        "t" : "PUENTE",
        "e" : True},
    "pueblo" : {
        "t" : "CENTRO PUEBLO",
        "e" : False},
    "campaña" : {
        "t" : "CAMPAÑA",
        "e" : False},
    "alcaldia" : {
        "t" : "TLAHUAC",
        "e" : False},
    "cueva" : {
        "t" : "CUEVA",
        "e" : False},
    "montaña" : {
        "t" : "MONTAÑA",
        "e" : True},
    "colina" : {
        "t" : "COLINA",
        "e" : True}
}

enemy_list = ["Chaca", "Morenista", "Perro"]

mobs = {
    "Morenista" :{
        "hp" :15,
        "at":3,
        "go":8
    },
    "Chaca" : {
        "hp" : 35,
        "at" : 5,
        "go" : 8
    },
    "Perro":{
        "hp" : 10,
        "at" : 10,
        "go" : 12
    },
    "Troca":{
        "hp" : 100,
        "at" : 8,
        "go" : 100
    }
}

def clear():
    subprocess.run("clear")

def draw():
    print("Xx------------------xX")

def bottom():
    print("0o--------------------------------------------------o0")

def curacion(amount):
    global Vida
    if Vida+amount < VidMax:
        Vida += amount
    else:
        Vida = VidMax
    print(nombre + " te haz regenerado " + str(Vida) + " de vida!")

def combate():
    global pelea, juego, run, Vida, pot, elix, oro

    enemigo = random.choice(enemy_list)
    hp = mobs[enemigo]["hp"]
    hpmax = hp
    atk = mobs[enemigo]["at"]
    g = mobs[enemigo]["go"]

    while pelea:
        clear()
        draw()
        print("Oh no! Aparecio un " + enemigo + "!")
        draw()
        print(enemigo + " Vida " + str(hp) + "/" + str(hpmax))
        print(nombre + " Vida " + str(Vida)+ "/" + str(VidMax))
        print("Pociones: " + str(pot))
        print("Elixir: " + str(elix))
        draw()
        print("1 - Atacar")
        if pot > 0:
            print("2 - USAR POCION (30 VIDA)")
        if elix > 0:
            print("3 - USAR ELIXIR (50 VIDA)")
        draw()

        decision=input("> ")
        if decision == "1":
            hp -= Atk
            print(nombre + " hizo " + str(Atk) + " de daño al wey de "+ enemigo + ".")
            if hp > 0:
                Vida -= atk
                print(enemigo + " navajeo " + str(atk) + " de daño a " + nombre + ".")
            
            input("> ")
        elif decision == "2":
            if pot > 0:
                pot -=1
                curacion(30)
                Vida -= atk
                print(enemigo + " navajeo " + str(atk) + " de daño a " + nombre + ".")

            else:
                print("No tienes pociones disponibles!")
            input("> ")

        elif decision == "3":
            if elix > 0:
                elix -=1
                curacion(50)
                Vida -= atk
                print(enemigo + " navajeo " + str(atk) + " de daño a " + nombre + ".")
            
            else:
                print("No tienes pociones disponibles!")
            input("> ")
            

        if Vida <= 0:
            print(enemigo + " ha matado a " + nombre + "..." )
            draw()
            pelea = False
            juego = False
            run = False
            print("FIN DEL JUEGO")
            input("> ")
            clear()
        if hp <= 0:
            print(nombre + " ha derrotado ha " + enemigo + "!")
            draw()
            pelea = False
            oro += g
            print("Obtuviste "+ str(g) + " de oro!")

            if random.randint(0,100) < 50:
                pot += 1
                print("Conseguiste 1 pocion!")
                input("> ")
                clear()

#Funcion de Guardado del juego
def guardar():
    list = [
        nombre,
        str(Vida),
        str(Atk),
        str(pot),
        str(elix),
        str(oro),
        str(x),
        str(y),
        str(key)
    ]

    f = open("load.txt", "w")
    for i in list:
        f.write(i + "\n")
    f.close()


#El juego
while run:
#Pantalla principal del juego
    while menu:
        clear() 
        draw()
        print("1, Nuevo Juego")
        print("2, Cargar Juego")
        print("3, Reglas")
        print("4, Quitar Juego")
        draw()
        #i+=1
    #i += 1

    #Elecciones pantalla principal 
    #Eficientar estos ELSE e IF. como los detesto
        if reglas:
            clear()
            bottom()
            print("No hay reglas como tal, Disfruta el juego :)")
            bottom()
            reglas = False
            eleccion = " "
            #eleccion =input("> ")
            input("> ")
        else:
            eleccion = input("# ")

        if eleccion == "1":
            clear()
            nombre = input("Ingresa tu nickname: ")
            menu= False
            juego = True 

        elif eleccion == "2":
            try:
                f = open("load.txt", "r")
                load_list =  f.readlines()

                if len(load_list) == 9 :
                    nombre = load_list[0][:-1]
                    Atk = int(load_list[2][:-1])
                    pot = int(load_list[3][:-1])
                    Vida = int(load_list[1][:-1])
                    elix = int(load_list[4][:-1])
                    oro = int(load_list[5][:-1])
                    x = int(load_list[6][:-1])
                    y = int(load_list[7][:-1])
                    key = bool(load_list[8][:-1])
                    clear()
                    print("La aventura continua "+ nombre +"!")
                    print("HP = ", Vida)
                    print("Elixir = ", elix)
                    print("Oro = ", oro)
                    input("> ")
                    menu = False
                    juego = True
                else: 
                    print("La partida no se guardo adecuadamente")
                    print("Corrupt File!")
                    input("> ")
            except OSError:
                print("No hay partidas guardadas")
                print("> ")

        elif eleccion == "3":
            reglas = True
        elif eleccion == "4":
            clear()
            quit()


    while juego:
        
        guardar()
        clear()

        if not standing:
            if biomas[mapa[y][x]]["e"]:
                if random.randint(0,100) <= 30:
                    pelea = True
                    combate()

        if juego:
            draw()
            print("Ubicación: " + biomas[mapa[y][x]]["t"])
            draw()
            print("Vida: " + str(Vida) + "/" + str(VidMax))
            print("Ataque: " + str(Atk))
            print("Pociones: " + str(pot))
            print("Elixir: " + str(elix))
            print("Oro: " + str(oro))
            print("COORD: ", x, y)
            draw()
            print("Presiona '0' para Salir y Guardar")
            if  y > 0:
                print("1 - Norte")
            if x < x_len:
                print("2 - Este")
            if y < y_len:
                print("3 - Sur")
            if x > 0:
                print("4 - Oeste")
            if pot > 0:
                print("5 - USAR POCION (30HP)" )
            if elix > 0:
                print("6 - USAR ELIXIR (50HP)")
            
            """Textro opcional para salida de partida"""
            #print("Presiona '0' para Salir y Guardar \nO escribe 'quit' para Salir sin Guardar")
            draw()
            dest= input("# ")
            
            if dest == "0":
                juego = False
                menu = True
                guardar()
            elif dest == "1":
                if y > 0 :
                    y -= 1
                    standig = False
            elif dest == "2":
                if x < x_len:
                    x +=1
                    standing = False
            elif dest == "3":
                if y <  y_len:
                    y +=1
                    standing = False
            elif dest == "4":
                if x > 0:
                    x -=1
                    standig = False
            elif dest == "5":
                if pot > 0:
                    pot -=1
                    curacion(30)
                else:
                    print("No tienes pociones disponibles!")
                input("> ")
                standing = True
            elif dest == "6":
                if elix > 0:
                    elix -=1
                    curacion(50)        
                else:
                    print("No tienes pociones disponibles!")
                input("> ")
                standing = True
            #Forzar salida del juego sin guardar
            elif dest == "quit":
                """Nota_01: Si juego != False se queda en el menu 'Presiona 0 para salir y Guardar' 
                aunque run = False"""
                juego = False
                #menu = False
                run = False
                clear()
            else:
                standing = True
