from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

x = 0.0
y = 0.0

def init():
    glClearColor(0, 0, 0, 1)

def draw_object():
    glBegin(GL_QUADS)
    glColor3f(0, 1, 1)

    glVertex2f(-0.1, -0.1)
    glVertex2f( 0.1, -0.1)
    glVertex2f( 0.1,  0.1)
    glVertex2f(-0.1,  0.1)

    glEnd()

def draw_text(x, y, text):
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(char))

def draw_menu():
    glColor3f(1, 1, 1)

    draw_text(-0.95, 0.8, "W - mover para cima")
    draw_text(-0.95, 0.7, "S - mover para baixo")
    draw_text(-0.95, 0.6, "A - mover para esquerda")
    draw_text(-0.95, 0.5, "D - mover para direita")

    draw_text(-0.5, -0.5, "Me liberte de minha prisão estatica, mestre!")

def display():
    global x, y

    glClear(GL_COLOR_BUFFER_BIT)

    glLoadIdentity()
    draw_menu()

    glPushMatrix()
    glTranslatef(x, y, 0)
    draw_object()
    glPopMatrix()

    glutSwapBuffers()

def keyboard(key, xx, yy):
    global x, y

    step = 0.05

    if key == b'w':
        y += step
    elif key == b's':
        y -= step
    elif key == b'a':
        x -= step
    elif key == b'd':
        x += step

    x = max(-0.9, min(0.9, x))
    y = max(-0.9, min(0.9, y))

    glutPostRedisplay()

def reshape(w, h):
    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1, 1, -1, 1)

    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(600, 600)
glutCreateWindow(b"Missao 1 - Objeto errante")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)

glutMainLoop()