import random
from js import document

# Compteurs globaux
victoires = 0
egalites = 0
defaites = 0

def pfc(choix_joueur):
    global victoires, egalites, defaites

    options = {"pierre": 1, "feuille": 2, "ciseaux": 3}
    noms = {1: "pierre", 2: "feuille", 3: "ciseaux"}

    hasard = random.randint(1, 3)
    choix_ordi = noms[hasard]

    # Affiche les choix
    document.getElementById("resultat").innerText = f"Tu as choisi {choix_joueur} !"
    document.getElementById("choix").innerText = f"L'ordinateur a choisi {choix_ordi} !"

    # Compare les résultats
    if options[choix_joueur] == hasard:
        document.getElementById("final").innerText = "Égalité 🤝"
        document.getElementById("final").style.color = "orange"
        egalites += 1
    elif (options[choix_joueur] == 1 and hasard == 3) or \
         (options[choix_joueur] == 2 and hasard == 1) or \
         (options[choix_joueur] == 3 and hasard == 2):
        document.getElementById("final").innerText = "Tu as gagné 🎉"
        document.getElementById("final").style.color = "green"
        victoires += 1
    else:
        document.getElementById("final").innerText = "Tu as perdu 😢"
        document.getElementById("final").style.color = "red"
        defaites += 1

    # Met à jour le score
    document.getElementById("score").innerText = f"Victoires : {victoires}   |   Égalités : {egalites}   |   Défaites : {defaites}"
