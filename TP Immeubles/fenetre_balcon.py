import turtle
from rectangle import rectangle
from trait import trait

def fenetre_balcon(x,y):
    '''
    Paramètres :
        x est l'abcisse du centre de la porte-fenetre-balcon
        y est l'ordonnée du sol du niveau de la porte-fenetre-balcon
    Remarque:
        Dessine une porte-fenetre avec balcon en 2 temps: la porte fenetre de 30 pixels de large par 50 pixels de hauteur
        puis le balcon
    '''
    # porte-fenetre
    turtle.fillcolor("lightblue")
    turtle.begin_fill()
    rectangle(x,y-20,30,50)
    turtle.end_fill()

    # balcon
    turtle.pensize(3)
    for i in range (7):
        rectangle(x+25-i*5,y-20,10,25)
    turtle.pensize(1)



if __name__ == '__main__':
    fenetre_balcon(0,0)
    # On ferme la fenêtre s'il y a un clique gauche
    turtle.exitonclick()