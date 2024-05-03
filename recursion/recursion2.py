# This Python file uses the following encoding: utf-8

# if__name__ == "__main__":
#     pass
import turtle
def draw_koh(lenght=3000.,deep=4):
    """Draws koh fractal with your deep"""
    if deep==1:
        x=lenght/3.
        turtle.forward(x)
        turtle.left(60)
        turtle.forward(x)
        turtle.right(120)
        turtle.forward(x)
        turtle.left(60)
        turtle.forward(x)
        return

        draw_koh(lenght/3.,deep-1)
        turtle.left(60)
        draw_koh(lenght/3.,deep-1)
        turtle.right(120)
        draw_koh(lenght/3.,deep-1)
        turtle.left(60)
        draw_koh(lenght/3.,deep-1)
