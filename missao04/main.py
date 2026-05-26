from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

s1, s2, s3 = 1, 1, 1
dir1, dir2, dir3 = 1, 1, 1

def init():
    glClearColor(0, 0, 0, 1)
    glEnable(GL_DEPTH_TEST)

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

    draw_text(-0.95, 0.9, "=== MISSAO 4 ===")
    draw_text(-0.95, 0.8, "Escala independente:")

    draw_text(-0.95, 0.7, "1 -> Objeto A (Cubo)")
    draw_text(-0.95, 0.6, "2 -> Objeto B (Piramide)")
    draw_text(-0.95, 0.5, "3 -> Objeto C (Circulo)")

    draw_text(-0.95, 0.3, "Cada tecla ativa scaling")
    draw_text(-0.95, 0.2, "independente por objeto")

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_cube():
    glutWireCube(1)

def draw_pyramid():
    glBegin(GL_TRIANGLES)

    glVertex3f(0,1,0)
    glVertex3f(-1,-1,1)
    glVertex3f(1,-1,1)

    glVertex3f(0,1,0)
    glVertex3f(1,-1,1)
    glVertex3f(1,-1,-1)

    glVertex3f(0,1,0)
    glVertex3f(1,-1,-1)
    glVertex3f(-1,-1,-1)

    glVertex3f(0,1,0)
    glVertex3f(-1,-1,-1)
    glVertex3f(-1,-1,1)

    glEnd()

def draw_circle(radius=1.0, segments=50):
    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(0, 0, 0)

    for i in range(segments + 1):
        angle = 2 * math.pi * i / segments
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        glVertex3f(x, y, 0)

    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(0,2,8, 0,0,0, 0,1,0)

    # Objeto 1 (cubo)
    glPushMatrix()
    glTranslatef(-3, 0, 0)
    glScalef(s1, s1, s1)
    glColor3f(1,0,0)
    draw_cube()
    glPopMatrix()

    # Objeto 2 (pirâmide)
    glPushMatrix()
    glTranslatef(0, 0, 0)
    glScalef(s2, s2, s2)
    glColor3f(0,1,0)
    draw_pyramid()
    glPopMatrix()

    # Objeto 3 (circulo)
    glPushMatrix()
    glTranslatef(3, 0, 0)
    glScalef(s3, s3, s3)
    glColor3f(0,0,1)
    draw_circle()
    glPopMatrix()
    draw_menu()

    glutSwapBuffers()

def keyboard(key, x, y):
    global s1, s2, s3
    global dir1, dir2, dir3

    step = 0.1

    if key == b'1':
        s1 += step * dir1
        if s1 > 2 or s1 < 0.5:
            dir1 *= -1

    elif key == b'2':
        s2 += step * dir2
        if s2 > 2 or s2 < 0.5:
            dir2 *= -1

    elif key == b'3':
        s3 += step * dir3
        if s3 > 2 or s3 < 0.5:
            dir3 *= -1

    glutPostRedisplay()

def reshape(w, h):
    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, w/h, 1, 50)

    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800,600)
glutCreateWindow(b"A Harmonia dos Tres Reinos")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)

glutMainLoop()