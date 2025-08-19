import turtle
import time 

def draw_heart():
    turtle.begin_fill()
    turtle.color("red")
    turtle.left(140)
    turtle.forward(180)

    turtle.circle(-90, 200)
    turtle.left(120)
    
    turtle.circle(-90, 200)
    turtle.forward(180)
    turtle.end_fill()

def animate_heart():
    screen = turtle.Screen()
    screen.bgcolor("blue")
    screen.title("love animation")

    heart = turtle.Turtle()
    heart.speed(2)
    heart.penup()
    heart.goto(0, 100)
    heart.pendown()

for _  in range(10): 
    draw_heart()
    time.sleep(0.5)
    

    turtle.done()