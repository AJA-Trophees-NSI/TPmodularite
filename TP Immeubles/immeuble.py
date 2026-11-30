# module immeuble

from couleur_aleatoire import couleur_aleatoire
from random import randint
from rdc import rdc
from etage import etage
from toit import toit
import turtle

def immeuble(x, y_sol):
    '''
    Paramètres
        x : abscisse du centre de l'étage
        y_sol : ordonnée du sol du la rue
    Cette fonction dessine un immeuble Le nombre d'étage est compris aléatoirement entre 0 et 4
    La couleur de la façade et la couleur de la porte sont tirées au hasard
    '''
    # Nombre d'étage (aléatoire)

    nbEtage = randint(0,4)

    #Couleurs des éléments (aléatoire)

    couleurPorte = couleur_aleatoire()
    couleurFacade = couleur_aleatoire()

    # Dessin du RDC

    rdc(x, y_sol, couleurFacade, couleurPorte)

    # Dessin des étages

    for i in range(nbEtage):
        etage(x, y_sol, couleurFacade, i+1)

    # Dessin du toit

    toit(x, y_sol, nbEtage)

if __name__ == '__main__':
    immeuble(0,0)
    # On ferme la fenêtre s'il y a un clique gauche
    turtle.exitonclick()