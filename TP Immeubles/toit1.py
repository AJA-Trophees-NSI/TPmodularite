import turtle
from trait import trait
def toit1(x, y_sol, niveau):
    '''
    Paramètres :
        x : abcisse du centre du toit
        y_sol : ordonnée du sol du la rue
        niveau : num du niveau (0 pour les rdc, ...)
    Cette fonction dessine un toit triangulaire noir de base 160 pixels
    et de hauteur centrale 40 pixels
    '''
    turtle.fillcolor("black")
    turtle.begin_fill()
    turtle.pensize(1)
    trait(x-80,y_sol+niveau*60+60,x+80,y_sol+niveau*60+60)
    turtle.pensize(1)
    turtle.left(180-26.57)
    turtle.forward(89.44)
    turtle.left(180-126.87)
    turtle.forward(89.44)
    turtle.left(180-26.57)
    turtle.end_fill()

if __name__ == '__main__':
    toit1(0,0,0)
    # On ferme la fenêtre s'il y a un clique gauche
    turtle.exitonclick()