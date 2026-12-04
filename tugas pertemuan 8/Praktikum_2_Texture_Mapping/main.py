
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from PIL import Image, ImageDraw
import random
import math

# ==========================================
# PRAKTIKUM 2 - TEXTURE MAPPING
# ==========================================

pygame.init()

WIDTH, HEIGHT = 1100, 750

pygame.display.set_caption("Praktikum 2 - Texture Mapping")
pygame.display.set_mode((WIDTH, HEIGHT), DOUBLEBUF | OPENGL)
pygame.key.set_repeat(150, 35)

title_font = pygame.font.SysFont("Segoe UI", 25, bold=True)
small_font = pygame.font.SysFont("Segoe UI", 16)
label_fonts = pygame.font.SysFont("Segoe UI", 17, bold=True)

# Pengaturan kamera
glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(45, WIDTH / HEIGHT, 0.1, 100)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

glEnable(GL_DEPTH_TEST)
glEnable(GL_TEXTURE_2D)
glEnable(GL_NORMALIZE)
glEnable(GL_BLEND)
glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
glShadeModel(GL_SMOOTH)

# Pengaturan pencahayaan
glEnable(GL_LIGHTING)
glEnable(GL_LIGHT0)

glLightfv(GL_LIGHT0, GL_POSITION, (0, 8, 8, 1))
glLightfv(GL_LIGHT0, GL_AMBIENT, (0.6, 0.6, 0.6, 1))
glLightfv(GL_LIGHT0, GL_DIFFUSE, (1, 1, 1, 1))
glLightfv(GL_LIGHT0, GL_SPECULAR, (1, 1, 1, 1))

glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, (0.3, 0.3, 0.3, 1))
glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 30)

glTexEnvi(GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_MODULATE)

glEnable(GL_FOG)
glFogi(GL_FOG_MODE, GL_LINEAR)
glFogfv(GL_FOG_COLOR, (0.12, 0.14, 0.18, 1))
glFogf(GL_FOG_START, 18)
glFogf(GL_FOG_END, 34)


# ==========================================
# MEMBUAT TEKSTUR KAYU
# ==========================================

def create_wood():
    size = 256
    img = Image.new("RGB", (size, size), (135, 75, 30))
    draw = ImageDraw.Draw(img)

    random.seed(10)

    for y in range(size):
        shade = random.randint(-12, 12)
        color = (
            max(0, min(255, 145 + shade)),
            max(0, min(255, 82 + shade)),
            max(0, min(255, 35 + shade))
        )
        draw.line((0, y, size, y), fill=color)

    for i in range(35):
        y = random.randint(0, size)
        color = random.choice([
            (90, 45, 20),
            (110, 55, 22),
            (170, 100, 45)
        ])
        draw.arc(
            (-30, y - 30, size + 30, y + 30),
            0, 180, fill=color, width=random.randint(1, 3)
        )

    for i in range(8):
        x = random.randint(0, size)
        y = random.randint(0, size)
        draw.ellipse(
            (x - 8, y - 4, x + 8, y + 4),
            outline=(75, 35, 15), width=2
        )

    return img


# ==========================================
# MEMBUAT TEKSTUR BATA
# ==========================================

def create_brick():
    size = 256
    img = Image.new("RGB", (size, size), (205, 190, 170))
    draw = ImageDraw.Draw(img)

    brick_height = 32
    brick_width = 64

    random.seed(20)

    for row in range(8):
        offset = 0 if row % 2 == 0 else -32

        for col in range(5):
            x = col * brick_width + offset
            y = row * brick_height

            color = random.choice([
                (155, 55, 40),
                (175, 65, 45),
                (190, 75, 50),
                (135, 45, 35),
                (205, 90, 60)
            ])

            draw.rectangle(
                (x + 2, y + 2, x + 62, y + 30),
                fill=color,
                outline=(90, 45, 35),
                width=2
            )

    return img


# ==========================================
# MEMBUAT TEKSTUR BATU
# ==========================================

def create_stone():
    size = 256
    img = Image.new("RGB", (size, size), (90, 90, 85))
    draw = ImageDraw.Draw(img)

    random.seed(30)

    for row in range(5):
        for col in range(5):
            x = col * 55 + random.randint(-8, 8)
            y = row * 52 + random.randint(-5, 5)

            color = random.choice([
                (125, 125, 115),
                (145, 145, 130),
                (105, 110, 100),
                (160, 155, 140),
                (90, 100, 90)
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
                outline=(55, 60, 55)
            )

    return img


# ==========================================
# MEMBUAT TEKSTUR KAIN
# ==========================================

def create_fabric():
    size = 256
    img = Image.new("RGB", (size, size), (25, 65, 145))
    draw = ImageDraw.Draw(img)

    for i in range(0, size, 6):
        draw.line(
            (i, 0, i, size),
            fill=(55, 105, 195),
            width=2
        )

        draw.line(
            (0, i, size, i),
            fill=(15, 45, 110),
            width=2
        )

    for i in range(0, size, 12):
        draw.line(
            (i, 0, i, size),
            fill=(85, 130, 210),
            width=1
        )

    return img


# ==========================================
# MENGUBAH GAMBAR MENJADI TEXTURE OPENGL
# ==========================================

def load_texture(image):
    image = image.convert("RGB")
    image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)

    glTexParameteri(
        GL_TEXTURE_2D,
        GL_TEXTURE_MIN_FILTER,
        GL_LINEAR_MIPMAP_LINEAR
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

    glGenerateMipmap(GL_TEXTURE_2D)

    return texture_id


# ==========================================
# MEMUAT SEMUA TEKSTUR
# ==========================================

textures = {
    "wood": load_texture(create_wood()),
    "brick": load_texture(create_brick()),
    "stone": load_texture(create_stone()),
    "fabric": load_texture(create_fabric())
}


# ==========================================
# MENGGAMBAR LANTAI
# ==========================================

def draw_floor():
    glDisable(GL_TEXTURE_2D)
    glDisable(GL_LIGHTING)

    glBegin(GL_QUADS)
    glColor3f(0.10, 0.13, 0.18)
    glVertex3f(-12, -1.52, -8)
    glVertex3f(12, -1.52, -8)
    glColor3f(0.20, 0.24, 0.30)
    glVertex3f(12, -1.52, 8)
    glVertex3f(-12, -1.52, 8)
    glEnd()

    glLineWidth(1)
    glBegin(GL_LINES)
    glColor4f(0.34, 0.38, 0.46, 0.55)

    for i in range(-12, 13):
        glVertex3f(i, -1.5, -8)
        glVertex3f(i, -1.5, 8)

        glVertex3f(-12, -1.5, i)
        glVertex3f(12, -1.5, i)

    glEnd()

    # Podium bawah untuk setiap objek
    for x in (-4.5, -1.5, 1.5, 4.5):
        glBegin(GL_TRIANGLE_FAN)
        glColor4f(0.32, 0.38, 0.48, 0.35)
        glVertex3f(x, -1.485, 0)
        glColor4f(0.08, 0.10, 0.14, 0.65)
        for angle in range(0, 361, 12):
            rad = math.radians(angle)
            glVertex3f(x + math.cos(rad) * 1.25,
                       -1.485,
                       math.sin(rad) * 0.75)
        glEnd()

        glBegin(GL_LINE_LOOP)
        glColor4f(0.55, 0.68, 0.82, 0.75)
        for angle in range(0, 360, 12):
            rad = math.radians(angle)
            glVertex3f(x + math.cos(rad) * 1.25,
                       -1.48,
                       math.sin(rad) * 0.75)
        glEnd()

    # Tanda bayangan lembut di lantai
    glDisable(GL_DEPTH_TEST)
    for x in (-4.5, -1.5, 1.5, 4.5):
        glBegin(GL_TRIANGLE_FAN)
        glColor4f(0.02, 0.03, 0.05, 0.48)
        glVertex3f(x, -1.475, 0)
        glColor4f(0.02, 0.03, 0.05, 0)
        for angle in range(0, 361, 15):
            rad = math.radians(angle)
            glVertex3f(x + math.cos(rad) * 1.05,
                       -1.475,
                       math.sin(rad) * 0.52)
        glEnd()
    glEnable(GL_DEPTH_TEST)

    glEnable(GL_LIGHTING)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# MENGGAMBAR KUBUS DENGAN UV MAPPING
# ==========================================

def draw_cube():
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
        normal = face[4]
        glNormal3fv(normal)

        for i in range(4):
            glTexCoord2fv(uv[i])
            glVertex3fv(vertices[face[i]])

    glEnd()


# ==========================================
# MENGGAMBAR BOLA DENGAN TEKSTUR BATA
# ==========================================

def draw_sphere():
    glBindTexture(GL_TEXTURE_2D, textures["brick"])
    glColor3f(1, 1, 1)

    quadric = gluNewQuadric()
    gluQuadricTexture(quadric, GL_TRUE)
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluSphere(quadric, 0.9, 48, 48)

    gluDeleteQuadric(quadric)


# ==========================================
# MENGGAMBAR SILINDER DENGAN TEKSTUR BATU
# ==========================================

def draw_cylinder():
    glBindTexture(GL_TEXTURE_2D, textures["stone"])
    glColor3f(1, 1, 1)

    quadric = gluNewQuadric()
    gluQuadricTexture(quadric, GL_TRUE)
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluCylinder(quadric, 0.7, 0.7, 1.7, 48, 10)

    # Tutup bagian bawah
    glPushMatrix()
    glRotatef(180, 1, 0, 0)
    gluDisk(quadric, 0, 0.7, 48, 1)
    glPopMatrix()

    # Tutup bagian atas
    glPushMatrix()
    glTranslatef(0, 0, 1.7)
    gluDisk(quadric, 0, 0.7, 48, 1)
    glPopMatrix()

    gluDeleteQuadric(quadric)


# ==========================================
# MENGGAMBAR KERUCUT DENGAN TEKSTUR KAIN
# ==========================================

def draw_cone():
    glBindTexture(GL_TEXTURE_2D, textures["fabric"])
    glColor3f(1, 1, 1)

    quadric = gluNewQuadric()
    gluQuadricTexture(quadric, GL_TRUE)
    gluQuadricNormals(quadric, GLU_SMOOTH)

    gluCylinder(quadric, 0.75, 0, 1.7, 48, 10)

    gluDeleteQuadric(quadric)


# ==========================================
# FUNGSI MENGGAMBAR SEMUA OBJEK
# ==========================================

def draw_objects(rotation):
    objects = [
        (-4.5, "cube"),
        (-1.5, "sphere"),
        (1.5, "cylinder"),
        (4.5, "cone")
    ]

    for x, obj in objects:
        glPushMatrix()

        glTranslatef(x, -0.2, 0)
        glRotatef(rotation, 0, 1, 0)

        if obj == "cube":
            draw_cube()

        elif obj == "sphere":
            draw_sphere()

        elif obj == "cylinder":
            glRotatef(-90, 1, 0, 0)
            draw_cylinder()

        elif obj == "cone":
            glRotatef(-90, 1, 0, 0)
            draw_cone()

        glPopMatrix()


# ==========================================
# ANTARMUKA VISUAL
# ==========================================

def draw_gl_text(text, x, y, font, color):
    surface = font.render(text, True, color)
    surface = surface.convert_alpha()
    width = surface.get_width()
    height = surface.get_height()

    glRasterPos2i(x, HEIGHT - y - height)
    glDrawPixels(
        width,
        height,
        GL_RGBA,
        GL_UNSIGNED_BYTE,
        pygame.image.tostring(surface, "RGBA", True)
    )


def draw_hud(auto_rotate, rotation):
    glDisable(GL_DEPTH_TEST)
    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    # Header transparan
    glBegin(GL_QUADS)
    glColor4f(0.055, 0.065, 0.085, 0.92)
    glVertex2f(0, HEIGHT - 58)
    glVertex2f(WIDTH, HEIGHT - 58)
    glColor4f(0.09, 0.11, 0.15, 0.92)
    glVertex2f(WIDTH, HEIGHT)
    glVertex2f(0, HEIGHT)
    glEnd()

    glBegin(GL_QUADS)
    glColor4f(0.42, 0.65, 0.90, 0.90)
    glVertex2f(28, HEIGHT - 58)
    glVertex2f(32, HEIGHT - 58)
    glVertex2f(32, HEIGHT - 54)
    glVertex2f(28, HEIGHT - 54)
    glEnd()

    draw_gl_text("TEXTURE MAPPING LAB", 44, 17, title_font, (238, 244, 250))
    status = "AUTO ROTATION: ON" if auto_rotate else "AUTO ROTATION: OFF"
    status_color = (112, 210, 180) if auto_rotate else (245, 166, 115)
    draw_gl_text(status, WIDTH - 260, 21, small_font, status_color)

    # Panel kontrol bawah
    panel_y = 38
    glBegin(GL_QUADS)
    glColor4f(0.055, 0.065, 0.085, 0.88)
    glVertex2f(28, panel_y)
    glVertex2f(WIDTH - 28, panel_y)
    glVertex2f(WIDTH - 28, panel_y + 44)
    glVertex2f(28, panel_y + 44)
    glEnd()

    draw_gl_text("SPASI  Rotasi", 48, HEIGHT - panel_y - 30, small_font, (210, 220, 232))
    draw_gl_text("<  >  Manual", 205, HEIGHT - panel_y - 30, small_font, (210, 220, 232))
    draw_gl_text("S / F12  Screenshot", 365, HEIGHT - panel_y - 30, small_font, (210, 220, 232))
    draw_gl_text("Esc  Keluar", 570, HEIGHT - panel_y - 30, small_font, (210, 220, 232))
    draw_gl_text("Sudut: {:03d}".format(int(rotation) % 360),
                 WIDTH - 160,
                 HEIGHT - panel_y - 30,
                 small_font,
                 (175, 195, 215))

    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)

    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)
    glEnable(GL_TEXTURE_2D)


# ==========================================
# MENYIMPAN SCREENSHOT
# ==========================================

def save_screenshot():
    data = glReadPixels(
        0, 0, WIDTH, HEIGHT,
        GL_RGBA,
        GL_UNSIGNED_BYTE
    )

    image = Image.frombytes(
        "RGBA",
        (WIDTH, HEIGHT),
        data
    )

    image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    image.convert("RGB").save("hasil_praktikum_2.png")

    print("Screenshot berhasil disimpan!")


# ==========================================
# PROGRAM UTAMA
# ==========================================

rotation = 0
auto_rotate = True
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

            elif event.key in (K_s, K_F12):
                save_screenshot()

    if auto_rotate:
        rotation += 0.3

    glClearColor(0.075, 0.090, 0.125, 1)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glTranslatef(0, 0, -14)
    glRotatef(12, 1, 0, 0)

    draw_floor()
    draw_objects(rotation)
    draw_hud(auto_rotate, rotation)

    pygame.display.flip()

pygame.quit()
