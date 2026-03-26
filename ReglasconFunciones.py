#Título
print()
print("✯ ━━━━━━ ✫ Práctica No. 5 - Regas del Juego Pac-Man ✫ ━━━━━━ ✯")
print()

#1era Función - Regla No. 1: Definir si Pac-Man se come un fantasma
#Condición "and": Solo da True si las dos condiciones son verdaderas
def eat_ghost(tiene_poder, tocando_fantasma):
	return tiene_poder and tocando_fantasma

#Mensaje en Consola
print("Regla No. 1 - Definir si Pac-Mac se come un Fantasma")
print("----------------------------------------------------")
print("Tiene poder y toca al fantasma:", eat_ghost(True, True))
print("Tiene poder y no toca al fantasma:", eat_ghost(True, False))
print("No tiene poder y toca al fantasma:", eat_ghost(False, True))
print("No tiene poder y no toca al fantasma:", eat_ghost(False, False))
print()

#2da Función - Regla No. 2: Definir si Pac-Man anota puntos
#Condición "or": Solo da True si al menos una condición es verdadera
def score(tocando_bolita_energia, tocando_punto):
	return tocando_bolita_energia or tocando_punto

#Mensaje en Consola
print("Regla No. 2 - Definir si Pac-Man anota puntos")
print("----------------------------------------------------")
print("Toca la bolita de energía o puntos:", score(True, True))
print("Solo toca la bolita de energía (no puntos):", score(True, False))
print("Solo toca puntos (no la bolita de energía):", score(False, True))
print("No toca nada:", score(False, False))
print()

#3ra Función  - Regla No. 3: Definir si Pac-Man pierde
#Condición "not": Devuelve el contrario del resultado (not True = False; not False = True)
def lose(tiene_poder, tocando_fantasma):
	return tocando_fantasma and not tiene_poder

#Mensaje en Consola
print("Regla No. 3 - Definir si Pac-Man pierde")
print("----------------------------------------------------")
print("Tiene poder y toca fantasma:", lose(True, True)) 
print("No tiene poder y toca al fantasma:", lose(False, True))  #Siendo esta verdadera porque pierde si toca al fantasma y NO tiene poder
print("No toca al fantasma:", lose(False, False)) 
print()

#4ta Función - Regla No. 4:  Definir si Pac-Man gana
#Condición "not": Devuelve el contrario del resultado (not True = False; not False = True)
def win(comio_todos_los_puntos, tiene_poder, tocando_fantasma):
	return comio_todos_los_puntos and not lose(tiene_poder, tocando_fantasma)

#Mensaje en Consola
print("Regla No. 4 - Definir si Pac-Man gana")
print("----------------------------------------------------")
print("Comió todos los puntos y no pierde:", win(True, False, False)) # Gana porque comió todo, no toca al fantasma y no pierde
print("Comió todos los puntos pero no tiene poder y tocó fantasma:", win(True, False, True))
print("No ha comido todos los puntos:", win(False, True, False))