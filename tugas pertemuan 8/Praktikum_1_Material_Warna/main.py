
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from PIL import Image
import math
import os

# Inisialisasi
pygame.init()
pygame.display.set_caption("Praktikum 1 - Model Warna dan Material")

WIDTH, HEIGHT = 1000, 700

pygame.display.set_mode(
    (WIDTH, HEIGHT),
    DOUBLEBUF | OPENGL
)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(45, WIDTH / HEIGHT, 0.1, 100.0)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

glEnable(GL_DEPTH_TEST)
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)
glEnable(GL_COLOR_MATERIAL)
glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

glEnable(GL_NORMALIZE)
glClearColor(0.78, 0.82, 0.88, 1.0)

# Pengaturan cahaya
glLightfv(GL_LIGHT0, GL_POSITION, (0, 8, 8, 1))
glLightfv(GL_LIGHT0, GL_AMBIENT, (0.45, 0.45, 0.45, 1))
glLightfv(GL_LIGHT0, GL_DIFFUSE, (1.0, 1.0, 1.0, 1))
glLightfv(GL_LIGHT0, GL_SPECULAR, (1, 1, 1, 1))

# Pengaturan material
def set_material(ambient, diffuse, specular, shininess):
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, ambient)
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, diffuse)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, specular)
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, shininess)

# Menggambar lantai
def draw_floor():
    glDisable(GL_LIGHTING)
    glColor3f(0.25, 0.28, 0.32)

    glBegin(GL_LINES)

    for i in range(-12, 13):
        glVertex3f(i, -1.5, -8)
        glVertex3f(i, -1.5, 8)

        glVertex3f(-12, -1.5, i)
        glVertex3f(12, -1.5, i)

    glEnd()
    glEnable(GL_LIGHTING)

# Menggambar alas objek
def draw_pedestal(x):
    glPushMatrix()
    glTranslatef(x, -1.1, 0)

    glColor3f(0.25, 0.28, 0.33)

    quadric = gluNewQuadric()
    gluCylinder(quadric, 0.9, 0.9, 0.25, 32, 1)

    glTranslatef(0, 0, 0.25)
    gluDisk(quadric, 0, 0.9, 32, 1)

    gluDeleteQuadric(quadric)
    glPopMatrix()

# Bola merah - plastik matte
def draw_matte_sphere():
    set_material(
        (0.5, 0.05, 0.05, 1),
        (0.9, 0.05, 0.05, 1),
        (0.1, 0.1, 0.1, 1),
        10
    )

    glColor3f(0.9, 0.05, 0.05)

    quadric = gluNewQuadric()
    gluSphere(quadric, 0.75, 40, 40)
    gluDeleteQuadric(quadric)

# Bola perak - material metal
def draw_metal_sphere():
    set_material(
        (0.35, 0.35, 0.35, 1),
        (0.65, 0.68, 0.72, 1),
        (1, 1, 1, 1),
        100
    )

    glColor3f(0.75, 0.78, 0.82)

    quadric = gluNewQuadric()
    gluSphere(quadric, 0.75, 40, 40)
    gluDeleteQuadric(quadric)

# Kubus biru - material transparan
def draw_glass_cube():
    set_material(
        (0.02, 0.1, 0.3, 0.45),
        (0.1, 0.5, 1.0, 0.45),
        (0.8, 0.9, 1.0, 0.45),
        60
    )

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glColor4f(0.1, 0.5, 1.0, 0.45)

    vertices = [
        (-0.6, -0.6, -0.6),
        (0.6, -0.6, -0.6),
        (0.6, 0.6, -0.6),
        (-0.6, 0.6, -0.6),
        (-0.6, -0.6, 0.6),
        (0.6, -0.6, 0.6),
        (0.6, 0.6, 0.6),
        (-0.6, 0.6, 0.6)
    ]

    faces = [
        (0, 1, 2, 3),
        (4, 5, 6, 7),
        (0, 1, 5, 4),
        (2, 3, 7, 6),
        (1, 2, 6, 5),
        (0, 3, 7, 4)
    ]

    glBegin(GL_QUADS)

    for face in faces:
        for vertex in face:
            glVertex3fv(vertices[vertex])

    glEnd()

    glDisable(GL_BLEND)
    glDisable(GL_LIGHTING)
    glColor3f(0.55, 0.8, 1.0)
    glBegin(GL_LINES)

    for face in faces:
        glVertex3fv(vertices[face[0]])
        glVertex3fv(vertices[face[1]])
        glVertex3fv(vertices[face[1]])
        glVertex3fv(vertices[face[2]])
        glVertex3fv(vertices[face[2]])
        glVertex3fv(vertices[face[3]])
        glVertex3fv(vertices[face[3]])
        glVertex3fv(vertices[face[0]])

    glEnd()
    glEnable(GL_LIGHTING)

# Silinder cokelat - material kayu
def draw_wood_cylinder():
    set_material(
        (0.3, 0.12, 0.03, 1),
        (0.55, 0.25, 0.08, 1),
        (0.15, 0.1, 0.05, 1),
        15
    )

    glColor3f(0.55, 0.25, 0.08)

    quadric = gluNewQuadric()
    gluCylinder(quadric, 0.55, 0.55, 1.4, 40, 10)

    glPushMatrix()
    glRotatef(180, 1, 0, 0)
    gluDisk(quadric, 0, 0.55, 40, 1)
    glPopMatrix()

    glTranslatef(0, 0, 1.4)
    gluDisk(quadric, 0, 0.55, 40, 1)

    gluDeleteQuadric(quadric)

# Kerucut biru - plastik glossy
def draw_glossy_cone():
    set_material(
        (0.02, 0.05, 0.3, 1),
        (0.05, 0.2, 0.9, 1),
        (0.9, 0.9, 1, 1),
        90
    )

    glColor3f(0.05, 0.2, 0.9)

    quadric = gluNewQuadric()
    gluCylinder(quadric, 0.65, 0, 1.5, 40, 10)

    gluDeleteQuadric(quadric)

# Daftar objek
objects = [
    (-4, "matte"),
    (-2, "metal"),
    (0, "glass"),
    (2, "wood"),
    (4, "glossy")
]

rotation = 0
camera_angle = 0
auto_rotate = True
clock = pygame.time.Clock()

# Fungsi screenshot
def save_screenshot():
    data = glReadPixels(
        0, 0, WIDTH, HEIGHT,
        GL_RGBA, GL_UNSIGNED_BYTE
    )

    image = Image.frombytes(
        "RGBA",
        (WIDTH, HEIGHT),
        data
    )

    image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    image.convert("RGB").save("hasil_praktikum_1.png")

    print("Screenshot berhasil disimpan!")

# Program utama
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():

        if event.type == QUIT:
            running = False

        if event.type == KEYDOWN:

            if event.key == K_ESCAPE:
                running = False

            elif event.key == K_SPACE:
                auto_rotate = not auto_rotate

            elif event.key == K_LEFT:
                rotation -= 10

            elif event.key == K_RIGHT:
                rotation += 10

            elif event.key == K_UP:
                camera_angle += 5

            elif event.key == K_DOWN:
                camera_angle -= 5

            elif event.key in (K_s, K_p, K_F12):
                save_screenshot()

    if auto_rotate:
        rotation += 0.3

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glTranslatef(0, -0.3, -13)
    glRotatef(camera_angle, 1, 0, 0)
    glRotatef(rotation, 0, 1, 0)

    draw_floor()

    # Menggambar semua objek
    for x, material in objects:

        draw_pedestal(x)

        glPushMatrix()
        glTranslatef(x, 0, 0)

        if material == "matte":
            draw_matte_sphere()

        elif material == "metal":
            draw_metal_sphere()

        elif material == "glass":
            draw_glass_cube()

        elif material == "wood":
            glTranslatef(0, -0.82, 0)
            glRotatef(-90, 1, 0, 0)
            draw_wood_cylinder()

        elif material == "glossy":
            glTranslatef(0, -0.82, 0)
            glRotatef(-90, 1, 0, 0)
            draw_glossy_cone()

        glPopMatrix()

    pygame.display.flip()

pygame.quit()
