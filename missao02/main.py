from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

angle_x = 0
angle_y = 0
angle_z = 0

def init():
    glClearColor(0, 0, 0, 1)
    glEnable(GL_DEPTH_TEST)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(0, 0, 5, 0, 0, 0, 0, 1, 0)

    glRotatef(angle_z, 0, 0, 1)
    glRotatef(angle_y, 0, 1, 0)
    glRotatef(angle_x, 1, 0, 0)

    glColor3f(0, 1, 1)
    glutSolidTeapot(1)

    glutSwapBuffers()

def keyboard(key, x, y):
    global angle_x, angle_y, angle_z

    step = 5

    if key == b'x':
        angle_x += step
    elif key == b'X':
        angle_x -= step
    elif key == b'y':
        angle_y += step
    elif key == b'Y':
        angle_y -= step
    elif key == b'z':
        angle_z += step
    elif key == b'Z':
        angle_z -= step

    glutPostRedisplay()

def reshape(w, h):
    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, w/h, 1, 50)

    glMatrixMode(GL_MODELVIEW)

glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 600)
glutCreateWindow(b"Os Eixos da Eternidade")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)

glutMainLoop()