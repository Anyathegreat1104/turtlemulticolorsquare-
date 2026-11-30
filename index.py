import turtle 
pen=turtle.Turtle()
colours=["red", "blue", "green", "purple"]
for colour in colours:
    pen.color(colour)
    for i in range(4):
        pen.forward(100)
        pen.right(90)
    pen.right(90)
turtle.done()