import pgzrun
from random import randint
WIDTH = 300
HEIGHT = 300
def draw():
    r = randint(0, 255)
    g = randint(0, 255)
    b = randint(0, 255)
    width = WIDTH
    height = HEIGHT - 200
    rect = Rect((0,0),(width,height))
    rect.center = 150,150
    screen.draw.rect(rect,(r,g,b))

pgzrun.go()