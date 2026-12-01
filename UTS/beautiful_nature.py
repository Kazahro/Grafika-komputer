"""
BEAUTIFUL NATURE - Realistic 2D Landscape Animation
UTS Grafika Komputer | Ilmu Komputer | Python + Tkinter

KONSEP GRAFIKA KOMPUTER YANG DITERAPKAN
1. Sistem koordinat dan representasi objek 2D.
2. Algoritma garis DDA (Digital Differential Analyzer).
3. Algoritma lingkaran Midpoint Circle.
4. Poligon dan geometric primitives untuk gunung, pohon, awan, dan objek lain.
5. Transformasi geometri: translasi, rotasi, scaling, dan refleksi.
6. Animasi berbasis frame dengan target FPS dan kontrol kecepatan.
7. Layering dan Z-order: langit -> gunung -> pepohonan/air terjun
   -> sungai -> objek depan -> panel informasi.

CARA MENJALANKAN DI THONNY
- Buka file beautiful_nature.py.
- Tekan F5 atau klik Run.
- Tekan SPACE untuk jeda/lanjut.
- Tekan UP/DOWN untuk mengubah kecepatan animasi.
- Tekan R untuk mengatur ulang animasi.
- Tekan ESC untuk keluar.

Library: tkinter, math, random (semua termasuk dalam instalasi standar Python).
"""

import tkinter as tk
import math
import random
import time

# ------------------------------ KONFIGURASI ------------------------------
WIDTH, HEIGHT = 1200, 760
TARGET_FPS = 30
FRAME_INTERVAL = int(1000 / TARGET_FPS)

root = tk.Tk()
root.title("BEAUTIFUL NATURE | 2D Computer Graphics")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.resizable(False, False)
root.configure(bg="#101d2a")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT,
                   bg="#8bc7e8", highlightthickness=0)
canvas.pack()

frame = 0
paused = False
speed = 1.0
last_tick = time.perf_counter()

# Posisi objek animasi
cloud_offsets = [0, 280, 650]
bird_x = -80
butterfly_x = 820
butterfly_y = 410
fish_x = 160
water_phase = 0

# Warna
SKY_TOP = "#5da9d6"
SKY_MID = "#a8d9ed"
SUN_GOLD = "#ffe7a1"
MOUNTAIN_DARK = "#526f79"
MOUNTAIN_MID = "#718f8a"
MOUNTAIN_LIGHT = "#9bb49d"
WATER = "#4aa9c5"
WATER_LIGHT = "#b8f1ec"
LEAF_DARK = "#245c45"
LEAF_MID = "#347c50"
LEAF_LIGHT = "#68a968"


# ------------------------------ ALGORITMA DASAR ------------------------------
def dda_line(x1, y1, x2, y2, color, width=1):
    """Menggambar garis dengan algoritma DDA."""
    dx, dy = x2 - x1, y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        canvas.create_rectangle(x1, y1, x1 + 1, y1 + 1,
                                fill=color, outline=color)
        return
    x_increment = dx / steps
    y_increment = dy / steps
    x, y = x1, y1
    points = []
    for _ in range(steps + 1):
        points.extend((round(x), round(y)))
        x += x_increment
        y += y_increment
    canvas.create_line(*points, fill=color, width=width,
                       capstyle=tk.ROUND, smooth=False)


def midpoint_circle(cx, cy, radius, color, fill=None, width=1):
    """Menggambar batas lingkaran memakai algoritma Midpoint Circle."""
    x, y = 0, int(radius)
    decision = 1 - int(radius)
    points = set()

    while x <= y:
        points.update({
            (cx + x, cy + y), (cx - x, cy + y),
            (cx + x, cy - y), (cx - x, cy - y),
            (cx + y, cy + x), (cx - y, cy + x),
            (cx + y, cy - x), (cx - y, cy - x)
        })
        x += 1
        if decision < 0:
            decision += 2 * x + 1
        else:
            y -= 1
            decision += 2 * (x - y) + 1

    if fill:
        canvas.create_oval(cx-radius, cy-radius, cx+radius, cy+radius,
                           fill=fill, outline="")
    for px, py in points:
        canvas.create_rectangle(px, py, px + width, py + width,
                                fill=color, outline=color)


def draw_polygon(points, fill, outline=None, width=1):
    """Menggambar poligon dari kumpulan koordinat."""
    flat = [coordinate for point in points for coordinate in point]
    canvas.create_polygon(*flat, fill=fill, outline=outline or fill,
                          width=width, joinstyle=tk.ROUND)


def transform_points(points, tx=0, ty=0, angle=0, scale=1.0,
                     reflect_x=False, reflect_y=False):
    """
    Transformasi geometri 2D:
    scaling -> refleksi -> rotasi -> translasi.
    Titik masukan relatif terhadap titik pusat objek.
    """
    radians = math.radians(angle)
    transformed = []
    for x, y in points:
        x *= scale
        y *= scale
        if reflect_x:
            x = -x
        if reflect_y:
            y = -y
        rx = x * math.cos(radians) - y * math.sin(radians)
        ry = x * math.sin(radians) + y * math.cos(radians)
        transformed.append((tx + rx, ty + ry))
    return transformed


# Alias agar pemanggilan transform() pada bagian objek tetap dikenali.
transform = transform_points


# ------------------------------ LATAR LANGIT ------------------------------
def draw_sky():
    # Gradasi sederhana dari beberapa pita warna.
    sky_colors = [
        "#4f9dcc", "#65add5", "#82c2df", "#a3d5e8",
        "#c4e5eb", "#dcebdc"
    ]
    band_height = HEIGHT // len(sky_colors) + 1
    for i, color in enumerate(sky_colors):
        canvas.create_rectangle(0, i * band_height, WIDTH,
                                120 + (i + 1) * band_height,
                                fill=color, outline=color)

    # Matahari dan cahaya halo: lingkaran memakai Midpoint Circle.
    for radius, color in [(88, "#9ccbdc"), (72, "#c5e2d8"), (57, SUN_GOLD)]:
        midpoint_circle(930, 135, radius, color, color)
    canvas.create_oval(906, 111, 954, 159,
                       fill="#fff5c9", outline="")

    # Sinar matahari menggunakan garis DDA.
    for angle in range(0, 360, 30):
        a = math.radians(angle)
        x1, y1 = 930 + math.cos(a) * 99, 135 + math.sin(a) * 99
        x2, y2 = 930 + math.cos(a) * 112, 135 + math.sin(a) * 112
        dda_line(x1, y1, x2, y2, "#f8e5ae", 2)


# ------------------------------ AWAN ------------------------------
def draw_cloud(cx, cy, scale=1.0):
    # Primitive lingkaran/oval membentuk awan.
    parts = [(-34, 8, 25), (-10, -8, 31), (20, 0, 27), (43, 10, 20)]
    for dx, dy, radius in parts:
        r = radius * scale
        x, y = cx + dx * scale, cy + dy * scale
        canvas.create_oval(x-r, y-r, x+r, y+r,
                           fill="#f4fbf7", outline="#e4f2ed", width=1)
    canvas.create_rectangle(cx-35*scale, cy, cx+44*scale, cy+18*scale,
                            fill="#f4fbf7", outline="")


def draw_clouds():
    global cloud_offsets
    for i in range(len(cloud_offsets)):
        x = (cloud_offsets[i] + frame * (0.35 + i*0.08) * speed) % (WIDTH + 180) - 90
        y = [145, 225, 105][i]
        draw_cloud(x, y, [0.85, 0.62, 0.72][i])


# ------------------------------ PEGUNUNGAN ------------------------------
def draw_mountains():
    # Pegunungan jauh.
    draw_polygon([
        (0, 405), (115, 270), (205, 350), (340, 220),
        (465, 370), (585, 250), (720, 390), (850, 255),
        (1000, 375), (1110, 285), (1200, 390), (1200, 540), (0, 540)
    ], "#8caeaa", "#789b9b", 2)

    # Salju di puncak gunung.
    draw_polygon([(270, 291), (340, 220), (408, 306), (372, 289),
                  (350, 306), (331, 278), (311, 302)], "#eef4e9", "#eef4e9")
    draw_polygon([(802, 305), (850, 255), (911, 315), (881, 297),
                  (861, 311), (845, 286), (829, 313)], "#eef4e9", "#eef4e9")
    draw_polygon([(1073, 330), (1110, 285), (1154, 340),
                  (1128, 326), (1112, 337), (1097, 316)], "#eef4e9")

    # Pegunungan tengah dengan bayangan.
    draw_polygon([(0, 455), (160, 325), (285, 435), (435, 305),
                  (580, 450), (730, 340), (900, 455), (1050, 350),
                  (1200, 455), (1200, 575), (0, 575)],
                 "#668b83", "#5b8078", 2)
    draw_polygon([(160, 325), (285, 435), (225, 410), (195, 382)],
                 "#8da99a", "#8da99a")
    draw_polygon([(435, 305), (580, 450), (510, 405), (470, 360)],
                 "#8da99a", "#8da99a")
    draw_polygon([(730, 340), (900, 455), (815, 410), (775, 380)],
                 "#8da99a", "#8da99a")


# ------------------------------ AIR TERJUN DAN SUNGAI ------------------------------
def draw_waterfall():
    # Tebing di belakang air terjun.
    draw_polygon([(490, 370), (735, 370), (710, 540), (515, 540)],
                 "#596f65", "#50665e", 2)

    # Aliran air utama.
    draw_polygon([(575, 365), (674, 365), (655, 550), (594, 550)],
                 "#65c5d2", "#b4e8df", 2)
    draw_polygon([(590, 370), (625, 370), (615, 545), (602, 545)],
                 "#d4f4e8", "#d4f4e8")
    draw_polygon([(643, 370), (663, 370), (642, 545), (630, 545)],
                 "#3d9dbb", "#3d9dbb")

    # Garis-garis aliran air bergerak.
    for i in range(13):
        x = 585 + (i * 7) % 82
        y = 390 + ((i * 43 + frame * 5 * speed) % 145)
        length = 12 + (i % 4) * 5
        dda_line(x, y, x + (i % 3 - 1) * 3, y + length,
                 "#d8fbf1" if i % 2 else "#5aaec4", 2)

    # Percikan di dasar air terjun.
    for i in range(8):
        x = 555 + ((i * 29 + frame * 2 * speed) % 160)
        y = 545 + math.sin((frame + i*11)/5) * 5
        midpoint_circle(x, y, 2 + i % 2, "#d9f7ed", "#d9f7ed")


def draw_river():
    # Sungai melebar ke arah depan untuk memberi kesan perspektif.
    draw_polygon([(580, 535), (670, 535), (1030, 760), (180, 760)],
                 "#3e9db8", "#b1e5db", 2)
    draw_polygon([(610, 545), (650, 545), (840, 760), (400, 760)],
                 "#66c4cf", "#66c4cf")

    # Gelombang/pantulan air.
    for i in range(24):
        x = (i * 61 + frame * 2.2 * speed) % 850 + 175
        y = 570 + (i * 31) % 175
        length = 12 + (i % 5) * 5
        dda_line(x, y, x + length, y - 2, "#b7eee4", 2)
    # Ikan kecil berenang di permukaan sungai.
    fish_y = 675 + math.sin(frame / 9) * 5
    fish_points = transform([(-13, 0), (0, -7), (13, 0), (0, 7)],
                            tx=fish_x, ty=fish_y, scale=0.8)
    draw_polygon(fish_points, "#f6c86d", "#fff0b3", 1)
    tail = transform([(-13, 0), (-22, -7), (-22, 7)],
                     tx=fish_x, ty=fish_y, reflect_x=(math.sin(frame/12) < 0))
    draw_polygon(tail, "#f0a95b", "#ffe1a2", 1)
    midpoint_circle(fish_x + 5, fish_y - 1, 1, "#263c40", "#263c40")


# ------------------------------ POHON DAN VEGETASI ------------------------------
def draw_tree(x, base_y, scale=1.0, style=0):
    # Batang pohon.
    trunk_w = 15 * scale
    canvas.create_polygon(x-trunk_w/2, base_y,
                          x+trunk_w/2, base_y,
                          x+4*scale, base_y-72*scale,
                          x-4*scale, base_y-72*scale,
                          fill="#76523c", outline="#63432f")
    # Cabang.
    dda_line(x, base_y-40*scale, x-22*scale, base_y-66*scale, "#76523c", max(1,int(3*scale)))
    dda_line(x, base_y-48*scale, x+24*scale, base_y-72*scale, "#76523c", max(1,int(3*scale)))

    # Tajuk dibuat dari beberapa lingkaran/oval bertumpuk.
    leaf_colors = [LEAF_DARK, LEAF_MID, LEAF_LIGHT]
    clusters = [(-22,-78,25), (4,-100,29), (28,-77,24), (0,-68,26)]
    for i, (dx,dy,r) in enumerate(clusters):
        rr = r * scale
        xx, yy = x + dx*scale, base_y + dy*scale
        fill = leaf_colors[(i+style) % len(leaf_colors)]
        canvas.create_oval(xx-rr, yy-rr, xx+rr, yy+rr,
                           fill=fill, outline="#2b6849", width=1)
    # Sorotan daun.
    canvas.create_oval(x-14*scale,base_y-111*scale,
                       x-2*scale,base_y-99*scale,
                       fill="#8dc17b",outline="")


def draw_vegetation():
    # Pohon latar dan semak di tepi sungai.
    draw_tree(70, 590, 1.45, 0)
    draw_tree(180, 570, 1.05, 1)
    draw_tree(1040, 580, 1.35, 2)
    draw_tree(1130, 600, 0.95, 1)

    # Rumput di tepi sungai.
    for i in range(65):
        x = (i * 37) % WIDTH
        y = 545 + (i * 19) % 110
        if x < 500 or x > 760:
            height = 8 + (i % 5) * 3
            dda_line(x, y, x-4, y-height, "#3b8053", 2)
            dda_line(x, y, x+4, y-height-2, "#67a96a", 2)

    # Bunga kecil.
    for x, y in [(125, 630), (245, 605), (980, 630), (1080, 650)]:
        midpoint_circle(x, y, 4, "#f6c7d6", "#f6c7d6")
        midpoint_circle(x, y, 2, "#f8d77d", "#f8d77d")


# ------------------------------ BURUNG DAN KUPU-KUPU ------------------------------
def draw_birds():
    # Sekawanan burung bergerak translasi dari kiri ke kanan.
    for i in range(3):
        x = bird_x + i * 28
        y = 270 + i * 17 + math.sin(frame/5 + i) * 5
        wing = 7 + abs(math.sin(frame/4 + i)) * 8
        dda_line(x-10, y, x, y-wing, "#344d53", 2)
        dda_line(x, y-wing, x+10, y, "#344d53", 2)


def draw_butterfly():
    # Kupu-kupu: translasi, rotasi, scaling dan refleksi sayap.
    flap = 0.55 + abs(math.sin(frame/4)) * 0.55
    x, y = butterfly_x, butterfly_y + math.sin(frame/8)*13
    left = transform([(-3,0),(-17,-13*flap),(-23,0),(-15,12*flap)],
                     tx=x, ty=y, angle=-12, scale=0.9)
    right = transform([(3,0),(17,-13*flap),(23,0),(15,12*flap)],
                      tx=x, ty=y, angle=12, scale=0.9, reflect_x=True)
    draw_polygon(left, "#f4a6d7", "#fff0fa", 1)
    draw_polygon(right, "#f4a6d7", "#fff0fa", 1)
    dda_line(x, y-7, x, y+8, "#563b54", 3)
    dda_line(x, y-5, x-6, y-12, "#563b54", 1)
    dda_line(x, y-5, x+6, y-12, "#563b54", 1)


# ------------------------------ PANEL INFORMASI ------------------------------
def draw_info_panel():
    canvas.create_rectangle(22, 20, 345, 104,
                            fill="#183746", outline="#d9f1e7", width=2)
    canvas.create_text(42, 45, anchor="w", text="BEAUTIFUL NATURE",
                       fill="#f5fff0", font=("Arial", 20, "bold"))
    canvas.create_text(43, 76, anchor="w",
                       text="A REALISTIC 2D LANDSCAPE ANIMATION",
                       fill="#d2eee5", font=("Arial", 8, "bold"))

    canvas.create_rectangle(930, 22, 1175, 102,
                            fill="#183746", outline="#d9f1e7", width=1)
    canvas.create_text(946, 42, anchor="w",
                       text=f"FPS TARGET : {TARGET_FPS}",
                       fill="#fff0bd", font=("Consolas", 10, "bold"))
    canvas.create_text(946, 64, anchor="w",
                       text=f"FRAME      : {frame:06d}",
                       fill="#e9f7f1", font=("Consolas", 10))
    state = "PAUSED" if paused else "RUNNING"
    canvas.create_text(946, 84, anchor="w",
                       text=f"STATUS     : {state}",
                       fill="#b9e8d8", font=("Consolas", 9, "bold"))

    canvas.create_rectangle(350, 715, 850, 746,
                            fill="#183746", outline="#b6ded3")
    canvas.create_text(600, 730,
        text="SPACE: PAUSE  |  UP/DOWN: SPEED  |  R: RESET  |  ESC: EXIT",
        fill="#e5f4ed", font=("Arial", 8, "bold"))


# ------------------------------ LOOP ANIMASI ------------------------------
def reset_animation(event=None):
    global frame, bird_x, butterfly_x, fish_x
    frame = 0
    bird_x, butterfly_x, fish_x = -80, 820, 160


def toggle_pause(event=None):
    global paused
    paused = not paused


def increase_speed(event=None):
    global speed
    speed = min(3.0, speed + 0.25)


def decrease_speed(event=None):
    global speed
    speed = max(0.25, speed - 0.25)


def animate():
    global frame, bird_x, butterfly_x, fish_x

    canvas.delete("all")

    # Z-order: langit -> awan -> gunung -> air terjun -> sungai
    # -> vegetasi depan -> hewan -> panel informasi.
    draw_sky()
    draw_clouds()
    draw_mountains()
    draw_waterfall()
    draw_river()
    draw_vegetation()
    draw_birds()
    draw_butterfly()
    draw_info_panel()

    if not paused:
        bird_x += 2.2 * speed
        if bird_x > WIDTH + 30:
            bird_x = -100

        butterfly_x += 1.5 * speed
        if butterfly_x > WIDTH + 40:
            butterfly_x = -40

        fish_x += 1.1 * speed
        if fish_x > 850:
            fish_x = 280

        frame += 1

    root.after(FRAME_INTERVAL, animate)


# Kontrol keyboard untuk demonstrasi.
root.bind("<space>", toggle_pause)
root.bind("<Up>", increase_speed)
root.bind("<Down>", decrease_speed)
root.bind("r", reset_animation)
root.bind("R", reset_animation)
root.bind("<Escape>", lambda event: root.destroy())

animate()
root.mainloop()
