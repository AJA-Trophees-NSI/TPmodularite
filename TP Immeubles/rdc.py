from facade import facade
from porte2 import porte2
from porte import porte
from fenetre import fenetre
import turtle
from random import randint

def rdc(x, y_sol, c_facade, c_porte):
    '''
    Paramètres
        x : (int) abscisse du centre
        y_sol : ordonnée du sol du la rue
        c_facade : couleur de la façade
        c_porte : couleur de la porte
    remarque:
        Cette fonction dessine le rdc en 2 étapes
        D'abord la façade
        Puis les 3 élements : 1 porte et 2 fenêtres disposées au hasard
    '''
    # Dessine la facade
    facade(x, y_sol, c_facade, 0)

    # Construit les 3 éléments (1 porte et 2 fenetres)
    portePos = randint(0,3)
    for i in range(3):
        if portePos == i:
            if randint(0,1) == 0:
                porte(x-40+i*40, y_sol, c_porte)
            else:
                porte2(x-40+i*40, y_sol, c_porte)
        else:
            fenetre(x-40+i*40, y_sol)

if __name__ == '__main__':
    rdc(0,0,"red","green")
    # On ferme la fenêtre s'il y a un clique gauche
    turtle.exitonclick()