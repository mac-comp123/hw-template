import turtle
import random

## Question 5 - Debug the 3 functions below

def drawHat(turt, height)
    """
    Draws the black hat of snowman with given height.  Assume the
    turtle is positioned in the correct location.  Returns to
    starting position when complete.
    :param turt: The turtle to be used
    :param height: The height of the hat
    """
    # Starting position in center bottom of hat.
    turt.color('black')
    turt.begin_fill()
    turt.forward(height / 2)
    turt.left(90)
    turt.forward(height)
    turt.left(90)
    turt.forward(height)
    turt.left(90)
    turt.forward(height)
    turt.left(90)
    turt.forward(height / 2)
    turt.end_fill()


drawSnowball(turt, radius):
    """
    Draws a single snowball for a snowman with the specified turtle and
    radius.  The snowball is drawn with the turtle's current color.
    Moves the turtle to the top of the snowball when complete.
    :param turt: The turtle to be used
    :param height: The radius of the snowball
    """
    turt = turtle.Turtle()
    turt.begin_fill()
    turt.circle(radius)
    turt.end_fill()
    turt.up()
    turt.left(90)
    turt.forward(radius * 2)
    turt.right(90)
    turt.down()


def drawSnowman(turt, height):
    """
    Draw a snowman with the specified turtle and height. The snowman
    is oriented vertically with "up" being the turtle's current
    orientation. The snowman is drawn with the turtle's current color.
    :param turt: The turtle to be used
    :param height: The height of the snowman
    """

    # We divide the height of the snowman into ten intervals.
    # the hat has height 1. The top, middle, and bottom snowballs
    # have heights 2, 3, and 4 respectively.
    interval = height / 10

    hatHeight = interval
    largeRadius = interval * 4 / 2
    medRadius = interval * 3 / 2
    smallRadius = interval * 2 / 2

    turt.right(90)
    for radius in [largeRadius, medRadius, smallRadius]:
        drawSnowball(radius)

    drawHat(turt, hatHeight)

    # move back to starting position
    turt.up()
    turt.left(90)
    turt.back(interval*9)
    turt.down()

## Question 6 - drawSnowmanArmy Function
def drawSnowmanArmy(numSnowmen):
    maxHeight = 300
    minX = -turtle.window_width() // 2 + 50
    maxX = +turtle.window_width() // 2 - 50
    minY = -turtle.window_height() // 2
    maxY = +turtle.window_height() // 2 - maxHeight

    # use the variables defined above in your solution to ensure that the
    # snowmen are of appropriate size and show on the screen.


# <<<<< Script for testing functions >>>>>

# Create a window for the drawing
window = turtle.Screen()

# Test each question one at a time.
# Uncomment the code to run the tests.
# To uncomment set of line, highlight them then click
#   control + / (Windows) or command + / (MacOS)

# TESTING QUESTION 5
# # Create some turtles for drawing
# turt1 = turtle.Turtle()
# turt2 = turtle.Turtle()
#
# turt1.speed(0)
# turt2.speed(0)
# turt1.color("blue")
# turt2.color("green")
#
# turt1.left(90) # face "up"
# drawSnowman(turt1, 200)
#
# turt2.up()
# turt2.forward(50)
# turt2.down()
# drawSnowman(turt2, 100)


# TESTING QUESTION 6
# drawSnowmanArmy(22)


window.exitonclick()
