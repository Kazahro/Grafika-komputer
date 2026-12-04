
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from PIL import Image, ImageDraw
import random
import math

# ==========================================
# MINI PROJECT: MATERIAL DAN TEXTURE SHOWCASE
# ==========================================

pygame.init()

WIDTH, HEIGHT = 1200, 750

pygame.display.set_caption("Mini Project - Material dan Texture Showcase")
pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)

# Pengaturan kamera
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(45, WIDTH / HEIGHT, 0.1, 100)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

glEnable(GL_DEPTH_TEST)
glEnable(GL_NORMALIZE)
glEnable(GL_COLOR_MATERIAL)
glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

# Pengaturan pencahayaan
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)

glLightfv(GL_LIGHT0, GL_POSITION, (0, 8, 10, 1))
glLightfv(GL_LIGHT0, GL_AMBIENT, (0.45, 0.45, 0.45, 1))
glLightfv(GL_LIGHT0, GL_DIFFUSE, (1, 1, 1, 1))
glLightfv(GL_LIGHT0, GL_SPECULAR, (1, 1, 1, 1))

glEnable(GL_COLOR_MATERIAL)
glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

# Pengaturan tekstur
glEnable(GL_TEXTURE_2D)
glTexEnvi(GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE)


# ==========================================
# 1. MEMBUAT TEKSTUR KAYU
# ==========================================

def create_wood():
    size = 256
    img = Image.new("RGB", (size, size), (130, 70, 30))
    draw = ImageDraw.Draw(img)

    random.seed(10)

    for y in range(size):
        shade = random.randint(-15, 15)
        color = (
            145 + shade,
            80 + shade,
            35 + shade
        )
        draw.line((0, y, size, y), fill=color)

    for i in range(45):
        y = random.randint(0, size)
        color = random.choice([
            (90, 45, 20),
            (110, 55, 25),
            (180, 110, 50)
        ])

        draw.arc(
            (-20, y - 20, size + 20, y + 20),
            0, 180,
            fill=color,
            width=2
        )

    return img


# ==========================================
# 2. MEMBUAT TEKSTUR BATU
# ==========================================

def create_stone():
    size = 256
    img = Image.new("RGB", (size, size), (80, 85, 80))
    draw = ImageDraw.Draw(img)

    random.seed(20)

    for row in range(5):
        for col in range(5):
            x = col * 55 + random.randint(-5, 5)
            y = row * 52 + random.randint(-5, 5)

            color = random.choice([
                (125, 125, 115),
                (145, 145, 135),
                (100, 110, 100),
                (160, 155, 140)
            ])

            points = [
                (x, y + 5),
                (x + 12, y),
                (x + 42, y + 3),
                (x + 52, y + 18),
                (x + 45, y + 42),
                (x + 10, y + 45),
                (x - 5, y + 25)
            ]

            draw.polygon(
                points,
                fill=color,
                outline=(50, 55, 50)
            )

    return img


# ==========================================
# 3. MEMBUAT TEKSTUR KAIN
# ==========================================

def create_fabric():
    size = 256
    img = Image.new("RGB", (size, size), (20, 60, 140))
    draw = ImageDraw.Draw(img)

    for i in range(0, size, 6):
        draw.line(
            (i, 0, i, size),
            fill=(65, 110, 190),
            width=2
        )

        draw.line(
            (0, i, size, i),
            fill=(10, 40, 100),
            width=2
        )

    return img


# ==========================================
# 4. MEMBUAT TEKSTUR BATA
# ==========================================

def create_brick():
    size = 256
    img = Image.new("RGB", (size, size), (200, 185, 165))
    draw = ImageDraw.Draw(img)

    random.seed(40)

    for row in range(8):
        offset = 0 if row % 2 == 0 else -32

        for col in range(5):
            x = col * 64 + offset
            y = row * 32

            color = random.choice([
                (160, 55, 40),
                (180, 65, 45),
                (195, 80, 55),
                (135, 45, 35)
            ])

            draw.rectangle(
                (x + 2, y + 2, x + 62, y + 30),
                fill=color,
                outline=(90, 45, 35),
                width=2
            )

    return img


# ==========================================
# MEMUAT TEKSTUR KE OPENGL
# ==========================================

def load_texture(image):
    image = image.convert("RGB")
    image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    texture_id = glGenTextures(1)

    glBindTexture(GL_TEXTURE_2D, texture_id)

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MIN_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MAG_FILTER,
        GL_LINEAR
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_S,
        GL_REPEAT
    )

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_WRAP_T,
        GL_REPEAT
    )

    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGB,
        image.width,
        image.height,
        0,
        GL_RGB,
        GL_UNSIGNED_BYTE,
        image.tobytes()
    )

    return texture_id


# Memuat seluruh tekstur
textures = {
    "wood": load_texture(create_wood()),
    "stone": load_texture(create_stone()),
    "fabric": load_texture(create_fabric()),
    "brick": load_texture(create_brick())
}


# ==========================================
# FUNGSI MATERIAL
# ==========================================

def set_material(ambient, diffuse, specular, shininess):
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, ambient)
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, diffuse)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, specular)
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, shininess)


# ==========================================
# LANTAI DAN GARIS GRID
# ==========================================

def draw_floor():
    glDisable(GL_TEXTURE_2D)
    glDisable(GL_LIGHTING)

    glBegin(GL_QUADS)
    glColor3f(0.10, 0.12, 0.16)
    glVertex3f(-12, -1.51, -8)
    glColor3f(0.16, 0.19, 0.24)
    glVertex3f(12, -1.51, -8)
    glColor3f(0.10, 0.12, 0.16)
    glVertex3f(12, -1.51, 8)
    glColor3f(0.16, 0.19, 0.24)
    glVertex3f(-12, -1.51, 8)
    glEnd()

    glBegin(GL_LINES)
    glColor4f(0.32, 0.38, 0.48, 0.35)
    for i in range(-12, 13):
        glVertex3f(i, -1.49, -8)
        glVertex3f(i, -1.49, 8)
        glVertex3f(-12, -1.49, i)
        glVertex3f(12, -1.49, i)
    glEnd()

    glEnable(GL_LIGHTING)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# ALAS OBJEK
# ==========================================

def draw_pedestal():
    glDisable(GL_TEXTURE_2D)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    quadric = gluNewQuadric()

    glPushMatrix()
    glRotatef(-90, 1, 0, 0)
    glColor3f(0.16, 0.18, 0.22)
    gluCylinder(
        quadric,
        0.85,
        0.85,
        0.18,
        32,
        1
    )
    glColor3f(0.30, 0.34, 0.41)
    gluDisk(quadric, 0, 0.85, 32, 1)
    glPopMatrix()

    gluDeleteQuadric(quadric)

    glDisable(GL_BLEND)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# OBJEK 1: KUBUS KAYU
# ==========================================

def draw_wood_cube():
    set_material(
        (0.4, 0.2, 0.08, 1),
        (1, 1, 1, 1),
        (0.15, 0.1, 0.05, 1),
        15
    )

    glBindTexture(GL_TEXTURE_2D, textures["wood"])
    glColor3f(1, 1, 1)

    vertices = [
        (-0.8, -0.8, -0.8),
        ( 0.8, -0.8, -0.8),
        ( 0.8,  0.8, -0.8),
        (-0.8,  0.8, -0.8),
        (-0.8, -0.8,  0.8),
        ( 0.8, -0.8,  0.8),
        ( 0.8,  0.8,  0.8),
        (-0.8,  0.8,  0.8)
    ]

    faces = [
        (0, 1, 2, 3, (0, 0, -1)),
        (4, 7, 6, 5, (0, 0, 1)),
        (0, 4, 5, 1, (0, -1, 0)),
        (3, 2, 6, 7, (0, 1, 0)),
        (1, 5, 6, 2, (1, 0, 0)),
        (0, 3, 7, 4, (-1, 0, 0))
    ]

    uv = [(0, 0), (1, 0), (1, 1), (0, 1)]

    glBegin(GL_QUADS)

    for face in faces:
        glNormal3fv(face[4])

        for i in range(4):
            glTexCoord2fv(uv[i])
            glVertex3fv(vertices[face[i]])

    glEnd()


# ==========================================
# OBJEK 2: BOLA LOGAM
# ==========================================

def draw_metal_sphere():
    glDisable(GL_TEXTURE_2D)

    set_material(
        (0.3, 0.3, 0.32, 1),
        (0.65, 0.68, 0.72, 1),
        (1, 1, 1, 1),
        110
    )

    glColor3f(0.8, 0.82, 0.85)

    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluSphere(quadric, 0.85, 48, 48)

    gluDeleteQuadric(quadric)

    glEnable(GL_TEXTURE_2D)


# ==========================================
# OBJEK 3: GELAS KACA TRANSPARAN
# ==========================================

def draw_glass():
    glDisable(GL_TEXTURE_2D)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glDepthMask(GL_FALSE)

    set_material(
        (0.5, 0.7, 0.8, 0.35),
        (0.5, 0.8, 1.0, 0.35),
        (1, 1, 1, 0.35),
        100
    )

    glColor4f(0.5, 0.8, 1.0, 0.35)

    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluCylinder(
        quadric,
        0.55,
        0.55,
        1.3,
        48,
        10
    )

    # Bibir gelas
    glColor4f(0.8, 0.9, 1.0, 0.5)

    glPushMatrix()
    glTranslatef(0, 0, 1.3)
    gluDisk(quadric, 0.48, 0.55, 48, 1)
    glPopMatrix()

    gluDeleteQuadric(quadric)

    glDepthMask(GL_TRUE)
    glDisable(GL_BLEND)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# OBJEK 4: TABUNG PLASTIK MERAH
# ==========================================

def draw_red_plastic():
    glDisable(GL_TEXTURE_2D)

    set_material(
        (0.5, 0.02, 0.02, 1),
        (0.85, 0.02, 0.02, 1),
        (1, 1, 1, 1),
        100
    )

    glColor3f(0.9, 0.02, 0.02)

    quadric = gluNewQuadric()
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluCylinder(
        quadric,
        0.65,
        0.65,
        1.4,
        48,
        10
    )

    gluDisk(quadric, 0, 0.65, 48, 1)

    glPushMatrix()
    glTranslatef(0, 0, 1.4)
    gluDisk(quadric, 0, 0.65, 48, 1)
    glPopMatrix()

    gluDeleteQuadric(quadric)

    glEnable(GL_TEXTURE_2D)


# ==========================================
# OBJEK 5: BOLA BATU
# ==========================================

def draw_stone_sphere():
    set_material(
        (0.35, 0.35, 0.32, 1),
        (1, 1, 1, 1),
        (0.1, 0.1, 0.1, 1),
        8
    )

    glBindTexture(GL_TEXTURE_2D, textures["stone"])
    glColor3f(1, 1, 1)

    quadric = gluNewQuadric()

    gluQuadricTexture(quadric, GL_TRUE)
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluSphere(quadric, 0.85, 48, 48)

    gluDeleteQuadric(quadric)


# ==========================================
# OBJEK 6: KAIN BIRU
# ==========================================

def draw_fabric():
    set_material(
        (0.2, 0.3, 0.6, 1),
        (1, 1, 1, 1),
        (0.1, 0.1, 0.2, 1),
        5
    )

    glBindTexture(GL_TEXTURE_2D, textures["fabric"])
    glColor3f(1, 1, 1)

    glBegin(GL_QUADS)

    glNormal3f(0, 1, 0)

    glTexCoord2f(0, 0)
    glVertex3f(-0.9, -0.7, -0.9)

    glTexCoord2f(2, 0)
    glVertex3f(0.9, -0.7, -0.9)

    glTexCoord2f(2, 2)
    glVertex3f(0.9, -0.9, 0.9)

    glTexCoord2f(0, 2)
    glVertex3f(-0.9, -0.9, 0.9)

    glEnd()


# ==========================================
# MENGGAMBAR SEMUA OBJEK
# ==========================================

def draw_scene_objects(rotation):

    objects = [
        (-6.0, "wood"),
        (-3.6, "metal"),
        (-1.2, "glass"),
        (1.2, "plastic"),
        (3.6, "stone"),
        (6.0, "fabric")
    ]

    for x, material in objects:

        glPushMatrix()

        glTranslatef(x, -0.15, 0)

        # Alas objek
        glPushMatrix()
        glTranslatef(0, -1.35, 0)
        draw_pedestal()
        glPopMatrix()

        glRotatef(rotation, 0, 1, 0)

        if material == "wood":
            glTranslatef(0, 0.1, 0)
            draw_wood_cube()

        elif material == "metal":
            glTranslatef(0, 0.15, 0)
            draw_metal_sphere()

        elif material == "glass":
            glRotatef(-90, 1, 0, 0)
            draw_glass()

        elif material == "plastic":
            glRotatef(-90, 1, 0, 0)
            draw_red_plastic()

        elif material == "stone":
            glTranslatef(0, 0.15, 0)
            draw_stone_sphere()

        elif material == "fabric":
            draw_fabric()

        glPopMatrix()


# ==========================================
# MENYIMPAN SCREENSHOT
# ==========================================

def save_screenshot():

    data = glReadPixels(
        0, 0,
        WIDTH, HEIGHT,
        GL_RGBA,
        GL_UNSIGNED_BYTE
    )

    image = Image.frombytes(
        "RGBA",
        (WIDTH, HEIGHT),
        data
    )

    image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    image.convert("RGB").save(
        "hasil_mini_project.png"
    )

    print("Screenshot berhasil disimpan!")


# ==========================================
# ANTARMUKA
# ==========================================

pygame.font.init()
title_font = pygame.font.SysFont("Segoe UI", 32, bold=True)
label_font = pygame.font.SysFont("Segoe UI", 18, bold=True)
small_font = pygame.font.SysFont("Segoe UI", 16)


def draw_gl_text(text, font, x, y, color=(255, 255, 255), alpha=255):
    surface = font.render(text, True, color)
    surface = surface.convert_alpha()
    w, h = surface.get_size()
    pixels = pygame.image.tostring(surface, "RGBA", True)

    glWindowPos2i(x, HEIGHT - y - h)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    glDrawPixels(w, h, GL_RGBA, GL_UNSIGNED_BYTE, pixels)


def draw_overlay(status_message="", screenshot_flash=0):
    glDisable(GL_DEPTH_TEST)
    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    # Header
    glBegin(GL_QUADS)
    glColor4f(0.055, 0.065, 0.095, 0.92)
    glVertex2f(0, HEIGHT - 82)
    glVertex2f(WIDTH, HEIGHT - 82)
    glColor4f(0.055, 0.065, 0.095, 0.92)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)
    glEnd()

    glColor3f(0.28, 0.82, 1.0)
    glBegin(GL_QUADS)
    glVertex2f(36, HEIGHT - 76)
    glVertex2f(116, HEIGHT - 76)
    glVertex2f(116, HEIGHT - 79)
    glVertex2f(36, HEIGHT - 79)
    glEnd()

    draw_gl_text("MATERIAL LAB", title_font, 36, 18, (235, 245, 255))
    draw_gl_text("Texture Showcase", small_font, 250, 31, (145, 160, 180))

    # Bottom help bar
    glBegin(GL_QUADS)
    glColor4f(0.055, 0.065, 0.095, 0.88)
    glVertex2f(0, 0)
    glVertex2f(WIDTH, 0)
    glVertex2f(WIDTH, 54)
    glVertex2f(0, 54)
    glEnd()

    draw_gl_text("SPACE  Auto rotate", small_font, 36, HEIGHT - 38, (205, 216, 230))
    draw_gl_text("ARROWS  Rotate", small_font, 218, HEIGHT - 38, (205, 216, 230))
    draw_gl_text("UP/DOWN  Zoom", small_font, 368, HEIGHT - 38, (205, 216, 230))
    draw_gl_text("R  Reset", small_font, 495, HEIGHT - 38, (205, 216, 230))
    draw_gl_text("S  Screenshot", small_font, 600, HEIGHT - 38, (205, 216, 230))

    # Material labels
    labels = [
        (198, "KAYU", "WOOD"),
        (398, "METAL", "CHROME"),
        (598, "KACA", "GLASS"),
        (798, "PLASTIK", "PLASTIC"),
        (998, "BATU", "STONE"),
        (1198, "KAIN", "FABRIC"),
    ]
    for center_x, name, kind in labels:
        card_x = center_x - 78
        glBegin(GL_QUADS)
        glColor4f(0.055, 0.065, 0.095, 0.82)
        glVertex2f(card_x, 68)
        glVertex2f(card_x + 156, 68)
        glVertex2f(card_x + 156, 118)
        glVertex2f(card_x, 118)
        glEnd()
        draw_gl_text(name, label_font, card_x + 16, HEIGHT - 118, (240, 246, 252))
        draw_gl_text(kind, small_font, card_x + 16, HEIGHT - 95, (123, 151, 174))

    if status_message:
        draw_gl_text(status_message, label_font, WIDTH // 2 - 110, 18, (120, 255, 190))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    glDisable(GL_BLEND)
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# PROGRAM UTAMA
# ==========================================

rotation = 0
auto_rotate = True
camera_zoom = -19
status_message = ""
status_timer = 0
dragging = False
last_mouse_x = 0

clock = pygame.time.Clock()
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

            elif event.key in (K_w, K_UP):
                camera_zoom = min(-14, camera_zoom + 1)

            elif event.key == K_DOWN:
                camera_zoom = max(-26, camera_zoom - 1)

            elif event.key == K_r:
                rotation = 0
                camera_zoom = -19
                auto_rotate = True
                status_message = "View reset"
                status_timer = 120

            elif event.key in (K_s, K_F12):
                save_screenshot()
                status_message = "Screenshot berhasil disimpan"
                status_timer = 120

        elif event.type == MOUSEBUTTONDOWN:
            if event.button == 1:
                dragging = True
                last_mouse_x = event.pos[0]
            elif event.button == 4:
                camera_zoom = min(-14, camera_zoom + 1)
            elif event.button == 5:
                camera_zoom = max(-26, camera_zoom - 1)

        elif event.type == MOUSEBUTTONUP:
            if event.button == 1:
                dragging = False

        elif event.type == MOUSEMOTION and dragging:
            dx = event.pos[0] - last_mouse_x
            rotation += dx * 0.45
            last_mouse_x = event.pos[0]

    if auto_rotate:
        rotation += 0.3

    glClearColor(0.12, 0.14, 0.18, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glTranslatef(0, 0, camera_zoom)
    glRotatef(12, 1, 0, 0)

    draw_floor()
    draw_scene_objects(rotation)

    if status_timer > 0:
        status_timer -= 1
    else:
        status_message = ""

    draw_overlay(status_message)

    pygame.display.flip()

pygame.quit()
