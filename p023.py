import turtle

def haromszog():
    turtle.pencolor("red")
    turtle.pensize(5)
    turtle.penup()
    turtle.goto(-75, 0)
    turtle.pendown()

    for i in range(3):
        turtle.forward(150)
        turtle.left(120)

    turtle.hideturtle()


def inditas():
    turtle.clear()
    haromszog()



#applikáció
ablak = turtle.Screen()
ablak.bgcolor("gray")

turtle.onkey(inditas, "s")
turtle.listen()
turtle.onkey(turtle.bye, "q")
turtle.mainloop()