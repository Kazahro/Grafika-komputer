import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches
import numpy as np

# =========================================
# 1. PENGATURAN TAMPILAN
# =========================================

fig, ax = plt.subplots(figsize=(12, 7))

fig.patch.set_facecolor('#e0f2fe')
ax.set_facecolor('#bae6fd')

ax.set_xlim(0, 12)
ax.set_ylim(0, 7)
ax.set_aspect('equal')
ax.axis('off')

ax.set_title(
    'MOTION & ROTATION',
    fontsize=23,
    fontweight='bold',
    color='#075985',
    pad=15
)

ax.text(
    6, 6.45,
    'ANIMASI TRANSLASI BOLA DAN ROTASI RODA',
    fontsize=12,
    color='#0369a1',
    ha='center',
    fontweight='bold'
)

# =========================================
# 2. BACKGROUND
# =========================================

# Matahari
sun = patches.Circle(
    (10.7, 5.7),
    0.45,
    facecolor='#facc15',
    edgecolor='#f59e0b',
    linewidth=2,
    zorder=1
)
ax.add_patch(sun)

# Awan
def make_cloud(x, y):

    for dx, dy, r in [
        (0, 0, 0.2),
        (0.25, 0.1, 0.28),
        (0.55, 0, 0.2)
    ]:

        cloud = patches.Circle(
            (x + dx, y + dy),
            r,
            facecolor='white',
            edgecolor='#e0f2fe',
            zorder=2
        )

        ax.add_patch(cloud)

make_cloud(1, 5.6)
make_cloud(5, 5.9)
make_cloud(8, 5.3)

# Rumput
grass = patches.Rectangle(
    (0, 0), 12, 1.1,
    facecolor='#86c96b',
    edgecolor='none',
    zorder=1
)
ax.add_patch(grass)

# Jalan
road = patches.Rectangle(
    (0, 1.1), 12, 0.35,
    facecolor='#64748b',
    edgecolor='none',
    zorder=2
)
ax.add_patch(road)

for x in range(13):
    ax.plot(
        [x, x + 0.45],
        [1.27, 1.27],
        color='#fef08a',
        linewidth=3,
        zorder=3
    )

# =========================================
# 3. AREA ANIMASI BOLA
# =========================================

ax.text(
    1, 5.0,
    'TRANSLASI BOLA',
    fontsize=12,
    color='#075985',
    fontweight='bold'
)

# Lintasan bola
ax.plot(
    [0.8, 11.2],
    [3.9, 3.9],
    color='white',
    linestyle='--',
    linewidth=2,
    alpha=0.8
)

# Bayangan bola
ball_shadow = patches.Ellipse(
    (1.5, 3.75),
    0.8, 0.15,
    color='#475569',
    alpha=0.25,
    zorder=3
)
ax.add_patch(ball_shadow)

# Bola merah
ball = patches.Circle(
    (1.5, 4.2),
    0.4,
    facecolor='#ef4444',
    edgecolor='#991b1b',
    linewidth=2,
    zorder=6
)
ax.add_patch(ball)

# Kilauan bola
ball_highlight = patches.Circle(
    (1.38, 4.34),
    0.11,
    facecolor='#fecaca',
    edgecolor='none',
    alpha=0.9,
    zorder=7
)
ax.add_patch(ball_highlight)

# =========================================
# 4. AREA ANIMASI RODA
# =========================================

ax.text(
    1, 2.8,
    'ROTASI RODA',
    fontsize=12,
    color='#075985',
    fontweight='bold'
)

# Pusat roda
cx = 8.2
cy = 2.35
radius = 0.85

# Ban luar
tire = patches.Circle(
    (cx, cy),
    radius,
    facecolor='#1f2937',
    edgecolor='#111827',
    linewidth=3,
    zorder=5
)
ax.add_patch(tire)

# Ban dalam
rim = patches.Circle(
    (cx, cy),
    0.65,
    facecolor='#cbd5e1',
    edgecolor='#475569',
    linewidth=3,
    zorder=6
)
ax.add_patch(rim)

# Lingkaran bagian tengah
inner = patches.Circle(
    (cx, cy),
    0.5,
    facecolor='#e2e8f0',
    edgecolor='#64748b',
    linewidth=2,
    zorder=7
)
ax.add_patch(inner)

# Jari-jari roda
spokes = []

for i in range(8):

    line, = ax.plot(
        [],
        [],
        color='#475569',
        linewidth=5,
        solid_capstyle='round',
        zorder=8
    )

    spokes.append(line)

# Pusat roda
hub = patches.Circle(
    (cx, cy),
    0.14,
    facecolor='#facc15',
    edgecolor='#92400e',
    linewidth=2,
    zorder=9
)
ax.add_patch(hub)

# Kilauan pusat roda
hub_light = patches.Circle(
    (cx - 0.04, cy + 0.05),
    0.035,
    color='white',
    zorder=10
)
ax.add_patch(hub_light)

# =========================================
# 5. PANEL INFORMASI
# =========================================

info = ax.text(
    9.5, 4.0,
    '',
    fontsize=10,
    color='#075985',
    fontweight='bold',
    linespacing=1.7,
    bbox=dict(
        boxstyle='round,pad=0.7',
        facecolor='white',
        edgecolor='#38bdf8',
        alpha=0.95
    ),
    zorder=12
)

frame_text = ax.text(
    6, 0.45,
    '',
    fontsize=12,
    color='#075985',
    fontweight='bold',
    ha='center'
)

# =========================================
# 6. FUNGSI ANIMASI
# =========================================

def update(frame):

    progress = frame / 599

    # TRANSLASI BOLA
    x = 1.5 + (9 * progress)

    ball.center = (x, 4.2)
    ball_highlight.center = (
        x - 0.12, 4.34
    )

    ball_shadow.center = (x, 3.75)

    # ROTASI RODA
    theta = frame * 0.12

    for i, line in enumerate(spokes):

        angle = theta + i * (2 * np.pi / 8)

        dx = 0.52 * np.cos(angle)
        dy = 0.52 * np.sin(angle)

        line.set_data(
            [cx, cx + dx],
            [cy, cy + dy]
        )

    # INFORMASI
    info.set_text(
        'ANIMATION STATUS\n'
        '-------------------\n'
        f'Frame       : {frame + 1}/600\n'
        f'Posisi Bola : {x:.2f}\n'
        f'Rotasi Roda : {np.degrees(theta) % 360:.1f}°\n'
        'Translasi   : Aktif\n'
        'Rotasi      : Aktif\n'
        'FPS         : 60'
    )

    frame_text.set_text(
        f'FRAME {frame + 1}  |  60 FPS  |  10 SECONDS'
    )

    return [
        ball,
        ball_highlight,
        ball_shadow,
        info,
        frame_text,
        hub_light
    ] + spokes


# =========================================
# 7. MENJALANKAN ANIMASI
# =========================================

ani = animation.FuncAnimation(
    fig,
    update,
    frames=600,
    interval=1000/60,
    blit=False,
    repeat=True
)

plt.tight_layout()

# Simpan menjadi GIF jika dibutuhkan
# ani.save(
#     'animasi_bola_roda.gif',
#     writer='pillow',
#     fps=60
# )

plt.show()