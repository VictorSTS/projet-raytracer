# Formules du cours
def add(u, v):
    return (u[0] + v[0], u[1] + v[1], u[2] + v[2])


def sub(u, v):
    return (u[0] - v[0], u[1] - v[1], u[2] - v[2])


def multiply(k, v):
    return (k * v[0], k * v[1], k * v[2])


def scalar(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]