futbol_dict = {
    "OFFSIDE": "Cuando alguien queda fuera o perdido en algo",
    "CHILENA": "Algo extremadamente difícil o impresionante",
    "TUNEL": "Humillar o dejar mal a alguien fácilmente",
    "HAT TRICK": "hacer tres goles",
            }

word = input("Escribe una palabra de futbol que no entiendas (¡con mayúsculas!): ")

if word in futbol_dict.keys():
    print(word, futbol_dict[word])
else:
    print('Palabra no registrada')
