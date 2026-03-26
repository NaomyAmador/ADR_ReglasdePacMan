#1era Función - Regla No. 1: Definir si Pac-Man se come un fantasma
#Condición "and": Solo da True si las dos condiciones son verdaderas
def eat_ghost(tiene_poder, tocando_fantasma):
	return tiene_poder and tocando_fantasma

#Mensaje en Consola
print("Regla No. 1 - Definir si PacMac se come un Fantasma")
print("Tiene poder y toca al fantasma:", eat_ghost(True, True))
print("Tiene poder y no toca al fantasma:", eat_ghost(True, False))
print("No tiene poder y toca al fantasma:", eat_ghost(False, True))
print("No tiene poder y no toca al fantasma:", eat_ghost(False, False))

