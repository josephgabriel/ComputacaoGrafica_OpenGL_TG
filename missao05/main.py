from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

scale_x = 1
scale_y = 1

def init():
    glClearColor(0, 0, 0, 1)

def draw_text(x, y, text):
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(char))

def draw_menu():
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(-1, 1, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glColor3f(1, 1, 1)

    draw_text(-0.95, 0.9, "=== MISSAO 5 ===")
    draw_text(-0.95, 0.8, "Espelhamento (Reflexo)")

    draw_text(-0.95, 0.7, "x -> Reflexo no eixo X")
    draw_text(-0.95, 0.6, "y -> Reflexo no eixo Y")

    draw_text(-0.95, 0.4, "Escala negativa aplicada")
    draw_text(-0.95, 0.3, "para inverter o objeto")

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_axes():
    glBegin(GL_LINES)

    # (vermelho)
    glColor3f(1, 0, 0)
    glVertex2f(-5, 0)
    glVertex2f(5, 0)

    # (verde)
    glColor3f(0, 1, 0)
    glVertex2f(0, -5)
    glVertex2f(0, 5)

    glEnd()

def draw_symbol():
    glColor3f(1, 1, 1)

    glBegin(GL_TRIANGLES)

    glVertex2f(0, 1)
    glVertex2f(-1, -1)
    glVertex2f(1, -1)

    glEnd()

    glBegin(GL_QUADS)

    glVertex2f(-0.3, -1)
    glVertex2f(0.3, -1)
    glVertex2f(0.3, -2)
    glVertex2f(-0.3, -2)

    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT)
    glLoadIdentity()

    draw_axes()

    glPushMatrix()

    glScalef(scale_x, scale_y, 1)

    glTranslatef(2, 0, 0)  

    draw_symbol()

    glPopMatrix()

    draw_menu()

    glutSwapBuffers()

def keyboard(key, x, y):
    global scale_x, scale_y

    if key == b'x':
        scale_y *= -1  # espelha no eixo X

    elif key == b'y':
        scale_x *= -1  # espelha no eixo Y

    glutPostRedisplay()

def reshape(w, h):
    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-5, 5, -5, 5)

    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
glutInitWindowSize(800, 600)
glutCreateWindow(b"O Encontro das Sombras")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)

glutMainLoop()