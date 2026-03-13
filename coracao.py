import turtle

window = turtle.Screen()
window.bgcolor("lightyellow")
window.title("Para você 💛")

pen = turtle.Turtle()
pen.color("yellow")
pen.fillcolor("yellow")
pen.pensize(3)
pen.speed(7)

pen.begin_fill()
pen.left(140)
pen.forward(224)

for _ in range(200):
    pen.right(1)
    pen.forward(2)

pen.left(120)

for _ in range(200):
    pen.right(1)
    pen.forward(2)

pen.forward(224)
pen.end_fill()

pen.up()
pen.goto(0, -70)
pen.down()
pen.color("black")
pen.write(
    "Para você que roubou o meu coração",
    align="center",
    font=("Arial", 16, "bold")
)

pen.hideturtle()
turtle.done()