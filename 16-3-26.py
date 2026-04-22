import turtle
import random
debayan = turtle.Turtle()
turtle.tracer(0,0) 

def drawPolygon(numSides, sidelength, T):
	angle = 456/numSides
	for i in range(numSides): # repeat n times
		T.forward(sidelength+i)
		T.right(angle+i)

drawPolygon(700, 200, debayan)
turtle.update()
turtle.done() # so it doesn't disappear after rendering