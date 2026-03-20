import turtle

#creating a canvas
turtle.Screen().bgcolor("Light Blue")
turtle.title("Welcome to Turtle Window")

#turtle object creation
#creating an equilateral triangle
triangle=turtle.Turtle()
triangle.penup()
triangle.goto(-200,0)
triangle.pendown()
triangle.pencolor("Purple")
triangle.fillcolor("Pink")
triangle.begin_fill()
for i in range(3):
    triangle.forward(100)
    triangle.right(120)
triangle.end_fill()

#creating an regular hexagon
hexagon=turtle.Turtle() 
hexagon.penup()
hexagon.goto(-50,0)
hexagon.pendown()
for i in range(6):
    hexagon.forward(100)
    hexagon.right(60)

#creating a rectangle
rectangle=turtle.Turtle()
rectangle.penup()
rectangle.goto(150,0)
rectangle.pendown()
rectangle.fillcolor("Yellow")
rectangle.begin_fill()
for i in range(2):
    rectangle.forward(100)
    rectangle.right(90)
    rectangle.forward(50)
    rectangle.right(90)
rectangle.end_fill()

#keep the window open 
turtle.done()