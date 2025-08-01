import turtle
drawing_board=turtle.Screen()
drawing_board.bgcolor("lightblue")
drawing_board.title("Drawing Board")

turtle_instance = turtle.Turtle()

def turtle_forward():
    turtle_instance.forward(60)
def rotate_angle_right():
    turtle_instance.right(10)
def rotate_angle_left():
    turtle_instance.left(10)
def rotate_angle_back():
    turtle_instance.back(60)
def clear_screen():
    turtle_instance.clear()
def turtle_return_home():
    turtle_instance.home()
def turtle_pen_up():
    turtle_instance.penup()
def turtle_pen_down():
    turtle_instance.pendown()
drawing_board.listen()
drawing_board.onkey(fun=turtle_forward,key="d")
drawing_board.onkeypress(fun=rotate_angle_right,key="w")
drawing_board.onkeypress(fun=rotate_angle_left,key="s")
drawing_board.onkey(fun=rotate_angle_back,key="a")
drawing_board.onkey(fun=clear_screen,key="c")
drawing_board.onkeypress(fun=turtle_return_home,key="f")
drawing_board.onkey(fun=turtle_pen_up,key="q")
drawing_board.onkey(fun=turtle_pen_down,key="e")
turtle.mainloop()