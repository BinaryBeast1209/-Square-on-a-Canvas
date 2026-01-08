import turtle

screen = turtle.Screen()
screen.title("Square using Turtle")

pen = turtle.Turtle()
pen.speed(3)

for _ in range(4):
    pen.forward(100)
    pen.right(90)

turtle.done()
