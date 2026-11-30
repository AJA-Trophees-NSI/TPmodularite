
import turtle
from trait import trait

# ----- Sol de la rue -----
def sol(y_sol):
    '''
    ParamÃ¨tres
        y_sol : ordonnÃ©e du sol du la rue
    Cete fonction dessine un trait horizontale de 3 pixels d'Ã©paisseur
    '''
    turtle.pensize(3)
    trait(-380,y_sol,380,y_sol)
    turtle.pensize(1)
    


if __name__ == '__main__':
    sol(0)
    # On ferme la fenÃªtre s'il y a un clique gauche
    turtle.exitonclick()