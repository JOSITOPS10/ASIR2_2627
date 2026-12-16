import turtle 
t = turtle.Turtle()
t.speed(100)


colores = ["red", "orange", "green", "gold", "blue", "purple"]

"""""
def cuadrado(lado):
    for i in range(4):
        t.forward(lado)
        t.right(90)

def triangulo(lado):
        for i in range(3):
            t.forward(lado)
            t.right(120)

def pentagono(lado):
        for i in range(5):
             t.forward(lado)
             t.right(72)

def hexagono(lado):
        for i in range(5):
             t.forward(lado)
             t.right(60)

def octagono(lado):
        for i in range(8):
             t.forward(lado)
             t.right(45)
"""""

# Funcion de un poligono 

def poligono(LongLado, NumLado, Grados):
    for i in range(NumLado):
        t.forward(LongLado)
        t.right(Grados)

for i in range(360):
    t.color(colores[i % len(colores)])
    poligono(50,6,60)
    t.right(15)

turtle.done()