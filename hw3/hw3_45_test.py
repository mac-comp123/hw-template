from hw3_45 import *


scrn = turtle.Screen()
scrn.delay(10)
scrn.setup(700, 700)
turt = turtle.Turtle()


def write_msg(tur, x, y, msg, font_size, font_color):
    """
    Write a message on the screen
    :param tur: the turtle object to use for writing
    :param x: x position for the message
    :param y: y position for the message
    :param msg: the message to write
    :param font_size: font size of the message
    :param font_color: font color of the message
    :return: nothing
    """
    tur.penup()
    tur.goto(x, y)

    curr_speed = tur.speed()
    tur.speed(1)

    curr_pencolor = tur.pencolor()
    tur.pencolor(font_color)

    tur.write(msg,
              True,
              "center",
              ('Arial', font_size, 'bold'))

    tur.speed(curr_speed)
    tur.pencolor(curr_pencolor)


def write_header(sc, tur, msg):
    """
    Write a header on the screen
    :param sc: screen object to write on
    :param tur: turtle object to use for writing
    :return: nothing
    """
    font_size = 14
    write_msg(tur,
              0,
              sc.window_height()/2.2 - 2*font_size,
              msg,
              font_size,
              "red")


def test_addTurtle():
    scrn.clear()
    write_header(scrn, turt, "Testing addTurtle Function")
    trtLn = []
    colors = ["orange", "blue"]
    num_turtles = 10

    for i in range(num_turtles):
        addTurtle(trtLn, colors)

    assert len(trtLn) == num_turtles

    # check if all are turtles
    for i in range(num_turtles):
        assert type(trtLn[i]) == turtle.Turtle

    # check if all are different turtles
    for i in range(num_turtles):
        for j in range(i+1, num_turtles):
            assert trtLn[i] != trtLn[j]

    # check if turtles are in the right place
    for i in range(10):
        assert trtLn[i].pos()[1] == i * -30
        assert trtLn[i].heading() == 90


def test_removeTurtle_empty():
    scrn.clear()
    write_header(scrn, turt, "Testing removeTurtle Function - Empty")

    trtLn = []
    removeTurtle(trtLn)
    assert len(trtLn) == 0


def test_removeTurtle_one():
    scrn.clear()
    write_header(scrn, turt, "Testing removeTurtle Function - One")

    trtLn = [turtle.Turtle()]
    trtLn[0].left(90)
    trtLn[0].up()
    time.sleep(2)
    removeTurtle(trtLn)
    assert len(trtLn) == 0
