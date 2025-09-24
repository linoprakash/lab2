import turtle
import math
n=int(input("enter the number"))

def draw_flower(petals=n, radius=100):
    angle = 360 / petals

    turtle.color("blue", "white") 
    turtle.speed(0)  
    turtle.bgcolor("white")

    for _ in range(petals):
        draw_petal(radius)
        turtle.left(angle)

    turtle.hideturtle()
    turtle.done()

def draw_petal(radius):
    turtle.begin_fill()
    for _ in range(2):
        turtle.circle(radius, 60)   
        turtle.left(120)           
    turtle.end_fill()


draw_flower(petals=n, radius=200)
