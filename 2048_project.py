# Projet réalisé par Antoine et Malone

# Note : durant un deplacement s'il n'y a aucun changement, on ne rajoute pas de tuile (avec une variable changement prenant valeurs True et False)

# Note2 : une grille est resoluble si et seulement si il y a deux entités similaires cote à cote ou qu'il y a du vide sur la grille

import copy as cp
import shelve as sh

# Creer une grille vide

def grille_vide():
    return [[[], [], [], []], [[], [], [], []], [[], [], [], []], [[], [], [], []]]

import random as rd

# Récupere les valeurs [x,y] de toutes les cases vides

def get_empty_cells(grille) : 
    empty_cells = []
    for i in range(len(grille)):
        for j in range(len(grille[i])):
            if grille[i][j] == []:
                empty_cells.append([i,j])
    return empty_cells

# Fais en sorte qu'une tuile aléatoire dans la grille soit égale à 2

def ajout_tuile_aleatoire(grille):
    try :
        cases_vides = get_empty_cells(grille)
        num_tuile_x_y = rd.randint(0,len(cases_vides)-1)
        tuile_x_y = cases_vides[num_tuile_x_y]
        grille[tuile_x_y[0]][tuile_x_y[1]] = 2
        return grille
    except ValueError :
        return grille

print(ajout_tuile_aleatoire([[4, 4, [], 4], [[], 4, 4, 4], [4, 4, 4, 4], [4, 4, 4, []]]))

# Creer une grille de base

def grille_de_base():
    grille = grille_vide()
    for i in range(2):
        grille = ajout_tuile_aleatoire(grille)
    return grille

# Récupère les voisins

def voisins(coordonnees_element):
    voisins_1 = []
    voisins_2 = []
    voisins_1.append([coordonnees_element[0] -1, coordonnees_element[1]])
    voisins_1.append([coordonnees_element[0] +1, coordonnees_element[1]])
    voisins_1.append([coordonnees_element[0], coordonnees_element[1] -1])
    voisins_1.append([coordonnees_element[0], coordonnees_element[1] +1])
    for i in range(len(voisins_1)):
        if voisins_1[i][0] != -1 and voisins_1[i][0] != 4 and voisins_1[i][1] != -1 and voisins_1[i][1] != 4 :
            voisins_2.append(voisins_1[i])
    return voisins_2

# Determine (bool) si la grille est résoluble

def test_grille_resoluble(grille):
    if len(get_empty_cells(grille)) > 0:
        return True
    for i in range(len(grille)):
        for j in range(len(grille[i])):
            for l in voisins([i,j]):
                if grille[l[0]][l[1]] == grille[i][j]:
                    return True
    return False

# Affiche la grille de manière correcte

def afficher_grille(grille):
    print("+----" * 4 + "+")
    for ligne in grille:
        for valeur in ligne:
            print(f"|{valeur}" + " " * (4 - len(str(valeur))) if valeur != [] else "|    ", end="")  # Remplace les 0 par un espace vide
        print("|")
        print("+----" * 4 + "+")
    return False

def vers_le_haut(grille):
    # On veut retourner une grille avec les éléments décalés vers le haut
    # On récupère le voisin du haut
    # Pour chaque élément de la grille, on va le déplacer si il n'y a rien au dessus de lui ainsi on obtiendra une grille centrée en haut
    # Ensuite on merge et résoud les déplacements
    # Si un nombre a déjà été fusioné il ne peut plus être refusioné
    grille2 = cp.deepcopy(grille)
    score_bonus = 0
    for alt in range(4):
        for num_ligne in range(1, len(grille2)):
            for elt_ligne in range(len(grille2[num_ligne])):  
                if grille2[num_ligne-1][elt_ligne] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne-1][elt_ligne] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []

    for i in range(1, len(grille2)):
        for j in range(len(grille2[i])):  
            if grille2[i-1][j] == grille2[i][j] != []:
                grille2[i-1][j] = grille2[i-1][j] * 2
                score_bonus = score_bonus + grille2[i-1][j]
                grille2[i][j] = []

    for alt in range(4):
        for i in range(1, len(grille2)):
            for j in range(len(grille2[i])):  
                if grille2[i-1][j] == [] and grille2[i][j] != []:
                    grille2[i-1][j] = grille2[i][j]
                    grille2[i][j] = []

    return [grille2, score_bonus]

def vers_le_bas(grille):
    grille2 = cp.deepcopy(grille)
    score_bonus = 0
    for alt in range(4):
        for num_ligne in reversed(range(len(grille2)-1)):
            for elt_ligne in range(len(grille2[num_ligne])):
                if grille2[num_ligne + 1][elt_ligne] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne + 1][elt_ligne] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []
    
    for i in reversed(range(len(grille2)-1)):
            for j in range(len(grille2[i])):
                if grille2[i + 1][j] == grille2[i][j] != []:
                    grille2[i+1][j] *= 2
                    score_bonus += grille2[i+1][j]
                    grille2[i][j] = []

    for alt in range(4):
        for num_ligne in reversed(range(len(grille2)-1)):
            for elt_ligne in range(len(grille2[num_ligne])):
                if grille2[num_ligne + 1][elt_ligne] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne + 1][elt_ligne] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []

    return [grille2, score_bonus]  

def vers_la_droite(grille):
    grille2 = cp.deepcopy(grille)
    score_bonus = 0
    for alt in range(4):
        for num_ligne in range(len(grille2)):
            for elt_ligne in reversed(range(len(grille2[num_ligne]) -1)):
                if grille2[num_ligne][elt_ligne +1] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne][elt_ligne +1] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []
    
    for num_ligne in range(len(grille2)):
        for elt_ligne in reversed(range(len(grille2[num_ligne]) -1)):
            if grille2[num_ligne][elt_ligne +1] == grille2[num_ligne][elt_ligne] != []:
                grille2[num_ligne][elt_ligne +1] *= 2
                score_bonus += grille2[num_ligne][elt_ligne +1]
                grille2[num_ligne][elt_ligne] = []

    for alt in range(4):
        for num_ligne in range(len(grille2)):
            for elt_ligne in reversed(range(len(grille2[num_ligne]) -1)):
                if grille2[num_ligne][elt_ligne +1] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne][elt_ligne +1] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []
    
    return [grille2, score_bonus]

def vers_la_gauche(grille):
    grille2 = cp.deepcopy(grille)
    score_bonus = 0
    for alt in range(4):
        for num_ligne in range(len(grille2)):
            for elt_ligne in range(1, len(grille2[num_ligne])):
                if grille2[num_ligne][elt_ligne -1] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne][elt_ligne -1] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []
    
    for num_ligne in range(len(grille2)):
        for elt_ligne in range(1, len(grille2[num_ligne])):
            if grille2[num_ligne][elt_ligne -1] == grille2[num_ligne][elt_ligne] != []:
                grille2[num_ligne][elt_ligne -1] *= 2
                score_bonus += grille2[num_ligne][elt_ligne -1]
                grille2[num_ligne][elt_ligne] = []

    for alt in range(4):
        for num_ligne in range(len(grille2)):
            for elt_ligne in range(1, len(grille2[num_ligne])):
                if grille2[num_ligne][elt_ligne -1] == [] and grille2[num_ligne][elt_ligne] != []:
                    grille2[num_ligne][elt_ligne -1] = grille2[num_ligne][elt_ligne]
                    grille2[num_ligne][elt_ligne] = []
    
    return [grille2, score_bonus]

def supprimer_2048(grille):
    grille2 = cp.deepcopy(grille)
    for i in range(len(grille2)):
        for j in range(len(grille2[i])):
            if grille2[i][j] == 2048:
                grille2[i][j] = []
                print("2048 !!!")
    return grille2

def sauvegarder_variable(nom, valeur, fichier="variables.db"):
    with sh.open(fichier) as db:
        db[nom] = valeur

def charger_variable(nom, fichier="variables.db"):
    with sh.open(fichier) as db:
        return db.get(nom, None)


# Le jeu 2048

def jeu_2048():
    current = grille_de_base()
    score = 0
    afficher_grille(current)
    while True:
        if not test_grille_resoluble(current):
            print(f"FIN DU JEU, VOUS AVEZ FAIT {score} POINTS !!!")
            return False
        sauvegarde = current
        touche = input("jouez : ")
        if touche.lower() == "z":
            current2 = vers_le_haut(current)[0]
            print(vers_le_haut(current)[1])
            score += vers_le_haut(current)[1]
        elif touche.lower() == "d":
            current2 = vers_la_droite(current)[0]
            print(vers_la_droite(current)[1])
            score += vers_la_droite(current)[1]
        elif touche.lower() == "q":
            current2 = vers_la_gauche(current)[0]
            print(vers_la_gauche(current)[1])
            score += vers_la_gauche(current)[1]
        elif touche.lower() == "s":
            current2 = vers_le_bas(current)[0]
            print(vers_le_bas(current)[1])
            score += vers_le_bas(current)[1]
        elif touche.lower() == "quit":
            return False
        else:
            changement = False
            print("non valide, réessayez")
            current2 = current
        current2 = supprimer_2048(current2)
        current = current2
        if current == sauvegarde:
            changement = False
        else:
            changement = True
        if changement == True:
            ajout_tuile_aleatoire(current)
        afficher_grille(current)
        print(f"Score : {score}")

jeu_2048()