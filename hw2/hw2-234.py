import turtle

## Question 2 - drawFoot Function


## Question 3 - drawPairOfFeet Function


## Question 4 - DrawManyPairs function


# <<<<< Script for testing functions >>>>>

# Create a window for the drawing
window = turtle.Screen()

# Create some turtles for drawing
trt1 = turtle.Turtle()
trt2 = turtle.Turtle()

trt1.speed(0)
trt2.speed(0)

trt2.color("brown")

# Test each question one at a time.
# Uncomment the code to run the tests.
# To uncomment set of line, highlight them then click
#   control + / (Windows) or command + / (MacOS)

# TESTING QUESTION 2

# # draw the foot at the basic starting location
# drawFoot(trt1, 100)
#
# # try drawing the foot in a different location
# trt2.up()
# trt2.goto(-100, -100)
# trt2.left(120)
# trt2.down()
# drawFoot(trt2, 75)


# TESTING QUESTION 3

# # draw the pair of footprints at the basic starting location
# drawPairOfFeet(trt1, 100)
#
# # try drawing the pair of footprints in a different location
# trt2.up()
# trt2.goto(-100, -100)
# trt2.left(120)
# trt2.down()
# drawPairOfFeet(trt2, 75)


# TESTING QUESTION 4

# # draw the 4 pairs of footprints in an arc
#
# trt1.up()
# trt1.goto(-300, 100)
# trt1.down()
# drawManyPairs(trt1)

# Leave this at the bottom of the script
window.exitonclick()
