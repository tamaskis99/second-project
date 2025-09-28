'''Feladat készítője: Kis Tamás József (LPGJPZ)
Beadandó feladat: A feladat egy stop táblát
próbál meg lerajzolni kb. 500 képpontban.
Az indítást az 's', a kilépést a 'q' betű végzi.'''

import turtle

def alakzat():
    turtle.hideturtle()
    turtle.pencolor("red")
    turtle.pensize(10)
    turtle.penup()
    turtle.goto(-167.5, -260)
    turtle.pendown()

    for i in range(6):
        turtle.forward(300)
        turtle.left(60)

    # 'S' betű
    turtle.penup()
    turtle.goto(-140, 80)
    turtle.pendown()
    turtle.goto(-240, 80)
    turtle.left(90)
    turtle.goto(-240, 0)
    turtle.left(90)
    turtle.goto(-140, 0)
    turtle.left(90)
    turtle.goto(-140, -80)
    turtle.right(90)
    turtle.goto(-240, -80)
    turtle.right(90)

    # 'T' betű
    turtle.penup()
    turtle.goto(-120, 80)
    turtle.pendown()
    turtle.goto(-20, 80)
    turtle.goto(-70, 80)
    turtle.left(90)
    turtle.goto(-70, -80)

    # 'O' betű
    turtle.penup()
    turtle.goto(0, 80)
    turtle.pendown()
    turtle.goto(0, -80)
    turtle.left(90)
    turtle.goto(100, -80)
    turtle.left(90)
    turtle.goto(100, 80)
    turtle.left(90)
    turtle.goto(0, 80)

    # 'P' betű
    turtle.penup()
    turtle.goto(120, -80)
    turtle.pendown()
    turtle.goto(120, 80)
    turtle.right(90)
    turtle.goto(210, 80)
    turtle.right(90)
    turtle.goto(210, 0)
    turtle.right(90)
    turtle.goto(120, 0)
    turtle.penup()





def inditas():
    turtle.clear()
    alakzat()



#applikáció
ablak = turtle.Screen()
ablak.bgcolor("gray")

turtle.onkey(inditas, "s")
turtle.listen()
turtle.onkey(turtle.bye, "q")
turtle.mainloop()