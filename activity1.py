import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().title("square")
turtle.Screen().setup(300,400)
pen=turtle.Turtle()
pen.color("black")
sides=4
length=100
angle=360/4
for i in range(4):
    pen.forward(length)
    pen.right(angle)
turtle.done()

