from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

shear = 0.0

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

    draw_text(-0.95, 0.9, "=== MISSAO CISALHAMENTO ===")

    draw_text(-0.95, 0.8, "h  -> aplicar cisalhamento")
    draw_text(-0.95, 0.7, "H  -> reduzir cisalhamento")
    draw_text(-0.95, 0.6, "z  -> restaurar forma original")

    draw_text(-0.95, 0.4, "Deformacao no eixo X")
    draw_text(-0.95, 0.3, "proporcional ao eixo Y")

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

def draw_cube():
    glColor3f(0.7, 0.7, 0.7)

    def v(x, y, z):
        # 🔥 cisalhamento aplicado aqui
        return (x + shear * y, y, z)

    glBegin(GL_QUADS)

    # frente
    glVertex3fv(v(-1, -1,  1))
    glVertex3fv(v( 1, -1,  1))
    glVertex3fv(v( 1,  1,  1))
    glVertex3fv(v(-1,  1,  1))

    # trás
    glVertex3fv(v(-1, -1, -1))
    glVertex3fv(v(-1,  1, -1))
    glVertex3fv(v( 1,  1, -1))
    glVertex3fv(v( 1, -1, -1))

    # esquerda
    glVertex3fv(v(-1, -1, -1))
    glVertex3fv(v(-1, -1,  1))
    glVertex3fv(v(-1,  1,  1))
    glVertex3fv(v(-1,  1, -1))

    # direita
    glVertex3fv(v( 1, -1, -1))
    glVertex3fv(v( 1,  1, -1))
    glVertex3fv(v( 1,  1,  1))
    glVertex3fv(v( 1, -1,  1))

    # topo
    glVertex3fv(v(-1,  1, -1))
    glVertex3fv(v(-1,  1,  1))
    glVertex3fv(v( 1,  1,  1))
    glVertex3fv(v( 1,  1, -1))

    # base
    glVertex3fv(v(-1, -1, -1))
    glVertex3fv(v( 1, -1, -1))
    glVertex3fv(v( 1, -1,  1))
    glVertex3fv(v(-1, -1,  1))

    glEnd()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    gluLookAt(4, 3, 6, 0, 0, 0, 0, 1, 0)

    glPushMatrix()
    draw_cube()
    glPopMatrix()

    draw_menu()

    glutSwapBuffers()

def keyboard(key, x, y):
    global shear

    if key == b'h':
        shear += 0.05   # aplica cisalhamento
    elif key == b'H':
        shear -= 0.05   # desfaz
    elif key == b'z':
        shear = 0.0     # reseta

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
glutCreateWindow(b"A Forja da Realidade Fluida")

init()

glutDisplayFunc(display)
glutKeyboardFunc(keyboard)
glutReshapeFunc(reshape)

glutMainLoop()