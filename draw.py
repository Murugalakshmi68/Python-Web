import turtle
def draw_square(size):
    for _ in range(4):
        turtle.forward(size)
        turtle.right(90)
turtle.speed(2)
draw_square(100)
turtle.exitonclick()        