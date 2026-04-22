import turtle

# ==== Drawing helpers ====================================
def drawPolygon(numSides, sideLength, T):
    """Draw a regular polygon with numSides sides of length sideLength."""
    angle = 360 / numSides
    for i in range(numSides):
        T.forward(sideLength)
        T.right(angle)

def drawTriangle(A, B, C, T):
    """Draw triangle with vertices A, B, C using turtle T."""
    T.penup()
    T.setpos(A)
    T.pendown()
    T.setpos(B)   # edge A -> B
    T.setpos(C)   # edge B -> C
    T.setpos(A)   # edge C -> A

def drawSierpinski(A, B, C, T, levels):
    """Recursively draw the Sierpinski triangle.
    
    Parameters
    ----------
    A, B, C : tuple (x, y)
        Vertices of the current triangle.
    T       : turtle.Turtle
        The turtle used for drawing.
    levels  : int
        Recursion depth. Stops when levels < 1.
    """
    if levels < 1:
        return                   # base case: nothing to draw

    drawTriangle(A, B, C, T)    # draw the current triangle outline

    # Compute midpoints of each side
    AB = ((A[0] + B[0]) / 2,  (A[1] + B[1]) / 2)
    BC = ((B[0] + C[0]) / 2,  (B[1] + C[1]) / 2)
    CA = ((C[0] + A[0]) / 2,  (C[1] + A[1]) / 2)

    # Recurse on the three corner sub-triangles
    drawSierpinski(A,  AB, CA, T, levels - 1)
    drawSierpinski(B,  BC, AB, T, levels - 1)
    drawSierpinski(C,  CA, BC, T, levels - 1)


# ==== Main ===================
debayan = turtle.Turtle()
turtle.tracer(-255, 255)

A = (150, -130)
B = (0, 130)
C = (-150, -130)

drawSierpinski(A, B, C, debayan, 7)   # 7 levels of recursion

turtle.update()
turtle.done()