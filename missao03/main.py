from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

angle_x = 0
angle_y = 0
angle_z = 0

tx, ty, tz = 0, 0, 0
sx, sy, sz = 1, 1, 1

blink = 0.0
direction = 1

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

    draw_text(-0.95, 0.9, "=== CONTROLES ===")

    draw_text(-0.95, 0.8, "Translacao:")
    draw_text(-0.95, 0.7, "t / T  -> eixo X")
    draw_text(-0.95, 0.6, "g / G  -> eixo Y")
    draw_text(-0.95, 0.5, "h / H  -> eixo Z")

    draw_text(-0.95, 0.4, "Rotacao:")
    draw_text(-0.95, 0.3, "x / X  -> eixo X")
    draw_text(-0.95, 0.2, "y / Y  -> eixo Y")
    draw_text(-0.95, 0.1, "z / Z  -> eixo Z")

    draw_text(-0.95, 0.0, "Escala:")
    draw_text(-0.95, -0.1, "r / R  -> eixo X")
    draw_text(-0.95, -0.2, "f / F  -> eixo Y")
    draw_text(-0.95, -0.3, "e / E  -> eixo Z")

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_ship():
    global blink

    glBegin(GL_TRIANGLES)

    glColor3f(1, 0, 0)
    glVertex3f(0, 0.5, 1.5)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)

    glColor3f(0, 1, 0)
    glVertex3f(0, 0.5, 1.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(0.5, 0.5, -1)

    glVertex3f(0, 0.5, 1.5)
    glVertex3f(0.5, 0.5, -1)
    glVertex3f(-0.5, 0.5, -1)

    glVertex3f(0, 0.5, 1.5)
    glVertex3f(-0.5, 0.5, -1)
    glVertex3f(-0.5, -0.5, 0.5)

    glColor3f(0, 0, 1)
    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, -1)

    glVertex3f(-0.5, -0.5, 0.5)
    glVertex3f(0.5, -0.5, -1)
    glVertex3f(-0.5, -0.5, -1)

    glColor3f(1, 1, 0)
    glVertex3f(-0.5, -0.2, 0)
    glVertex3f(-2, -0.2, -0.5)
    glVertex3f(-0.5, -0.2, -1)

    glColor3f(1, 0, 1)
    glVertex3f(0.5, -0.2, 0)
    glVertex3f(2, -0.2, -0.5)
    glVertex3f(0.5, -0.2, -1)

    glEnd()

    glBegin(GL_QUADS)
    glColor3f(1, blink, 0)

    glVertex3f(-0.3, -0.3, -1.2)
    glVertex3f(0.3, -0.3, -1.2)
    glVertex3f(0.3, 0.3, -1.2)
    glVertex3f(-0.3, 0.3, -1.2)

    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    gluLookAt(0, 1, 6, 0, 0, 0, 0, 1, 0)
    draw_menu()
    
    glPushMatrix()
    
    glTranslatef(tx, ty, tz)
    glScalef(sx, sy, sz)
    glRotatef(angle_x, 1, 0, 0)
    glRotatef(angle_y, 0, 1, 0)
    glRotatef(angle_z, 0, 0, 1)
    
    draw_ship()
    
    glPopMatrix()
    glutSwapBuffers()

def update(value):
    global blink, direction

    blink += 0.05 * direction

    if blink > 1:
        blink = 1
        direction = -1
    elif blink < 0:
        blink = 0
        direction = 1

    glutPostRedisplay()
    glutTimerFunc(30, update, 0)

def keyboard(key, x, y):
    global angle_x, angle_y, angle_z
    global tx, ty, tz
    global sx, sy, sz

    step = 0.2
    angle = 5
    scale = 0.1

    # Translação (3 eixos)
    if key == b't':
        tx += step
    elif key == b'T':
        tx -= step

    elif key == b'g':
        ty += step
    elif key == b'G':
        ty -= step

    elif key == b'h':
        tz += step
    elif key == b'H':
        tz -= step

    # Rotação (3 eixos)
    elif key == b'x':
        angle_x += angle
    elif key == b'X':
        angle_x -= angle

    elif key == b'y':
        angle_y += angle
    elif key == b'Y':
        angle_y -= angle

    elif key == b'z':
        angle_z += angle
    elif key == b'Z':
        angle_z -= angle

    # Escala (3 eixos)
    elif key == b'e':
        sz += scale
    elif key == b'E':
        sz -= scale

    elif key == b'r':
        sx += scale
    elif key == b'R':
        sx -= scale

    elif key == b'f':
        sy += scale
    elif key == b'F':
        sy -= scale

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
glutCreateWindow(b"O Nucleo da Manipulacao Tripla")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)
glutTimerFunc(0, update, 0)

glutMainLoop()