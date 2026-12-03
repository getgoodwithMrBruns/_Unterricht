import turtle
import random
screen = turtle.Screen()
screen.bgcolor()

hidey = turtle.Turtle()
seeky = turtle.Turtle()

hidey.color("green")
hidey.shape("turtle")
seeky.color("orange")
seeky.shape("turtle")

def sXY(x, y):
    seeky.goto(x, y)

    if seeky.distance(hidey) <= 150:
        seeky.write("Found you!", font = ("Arial", 14, "normal"))
    else:
        seeky.write("Where are you, hidey?")

# jetzt das ganze als random
def sR(a,b):
    seeky.goto(random.randint(a,b), random.randint(a,b))
    if seeky.distance(hidey) <= 150:
            seeky.write("Found you!", font = ("Arial", 14, "normal"))
    else:
        seeky.write("Where are you, hidey?")
    