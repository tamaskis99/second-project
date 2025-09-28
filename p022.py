import turtle

def negyzet():
    turtle.pencolor("blue")
    turtle.pensize(5)
    turtle.penup()
    turtle.goto(-50, 50)
    turtle.pendown()

    for i in range(4):
        turtle.forward(100)
        turtle.right(90)

    turtle.hideturtle()

def pont(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.dot(20, "red")

def dobas():
    import random
    turtle.clear()
    negyzet()

    szam = random.randint(1, 6)
    if szam == 1:
        pont(0, 0)
    elif szam == 2:
        pont(-30, 30)
        pont(30, -30)
    elif szam == 3:
        pont(0, 0)
        pont(-30, 30)
        pont(30, -30)
    elif szam == 4:
        pont(30, 30)
        pont(-30, -30)
        pont(-30, 30)
        pont(30, -30)
    elif szam == 5:
        pont(0, 0)
        pont(30, 30)
        pont(-30, -30)
        pont(-30, 30)
        pont(30, -30)
    elif szam == 6:
        pont(30, 30)
        pont(-30, -30)
        pont(-30, 0)
        pont(30, 0)
        pont(-30, 30)
        pont(30, -30)




#applikáció
ablak = turtle.Screen()
ablak.bgcolor("gray")

turtle.onkey(dobas, "d")
turtle.listen()
turtle.onkey(turtle.bye, "Escape")
turtle.mainloop()












####################################

def negyszog(d, e):
    ker = 2 * d + 2 * e
    ter = d * e
    if d == e:
        alakzat = "négyzet"
    else:
        alakzat = "téglalap"
    return ker, ter, alakzat

if __name__ == '__main__':

    a = 4
    b = 4

    eredmeny = negyszog(a, b)
    print(f"A {eredmeny[2]} kerulet = ", eredmeny[0])
    print(f"A {eredmeny[2]} terület = ", eredmeny[1])
    print("Saját hívás!")

