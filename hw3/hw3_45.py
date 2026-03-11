import turtle
import random
import time

# Functions needed for the line simulation.
def drawPond():
    """Creates a turtle to draw a pond on the screen.  This pond is
    the destination of the waiting turtles.
    Do NOT modify this function """
    t = turtle.Turtle()
    t.ht()
    t.speed(0)
    t.color("blue")
    t.up()
    t.goto(50, 40)
    for i in range(10):
        t.begin_fill()
        t.circle(100)
        t.end_fill()
        t.left(360/10)
        t.forward(100)


def lineSimulation(num):
    """Performs a simulation of turtles waiting in a line to get into a pond.  Turtles are added and
    removed from the line num times.
    Do NOT modify this function"""
    scrn = turtle.Screen()
    scrn.bgcolor("medium sea green")
    scrn.delay(5)
    drawPond()
    colors = ['red', 'orange', 'yellow', 'magenta', 'white', 'purple', 'black', 'brown']
    line = []
    for i in range(num):
        if (len(line) == 0):
            next = 'add'
        else:
            next = random.choice(['add', 'remove'])
        if next == 'add':
            addTurtle(line, colors)
        elif next == 'remove':
            removeTurtle(line)
        time.sleep(1)
    scrn.exitonclick()


# TODO: Fill out the function below
def addTurtle(lineOfTurtles, listOfColors):
    pass


# TODO: Fill out the function below
def removeTurtle(lineOfTurtles):
    pass


if __name__ == '__main__':
    lineSimulation(30)

