from math import sqrt

def raiz_ecuacion_segundo_grado(a, b, c):

    if a == 0:
        return None

    if b == 0 and c == 0:
        return 0

    if c == 0:
        return (0, -b / a)

    discriminante = b**2 - 4*a*c

    if discriminante < 0:
        return None

    if discriminante == 0:
        solucion = -b / (2*a)
        return (solucion,)

    raiz = sqrt(discriminante)
    x1 = (-b + raiz) / (2*a)
    x2 = (-b - raiz) / (2*a)

    return (x1, x2)