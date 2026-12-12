#ex1
phrase = "python est simple et python est puissant et python plait"


mots = phrase.split()
print(mots)

compteur = {}
for mot in mots:
    if mot in compteur:
        compteur[mot] += 1
    else:
        compteur[mot] = 1


for mot, nb in compteur.items():
    print(mot, ":", nb)

print("Mots qui apparaissent 1 fois :")
for mot, nb in compteur.items():
    if nb == 1:
        print(mot)

