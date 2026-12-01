import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches
import numpy as np

# =====================================
# 1. PENGATURAN CANVAS
# =====================================

fig, ax = plt.subplots(figsize=(12, 7))

fig.patch.set_facecolor('#080d25')
ax.set_facecolor('#080d25')

ax.set_xlim(-4, 6)
ax.set_ylim(-3, 4)
ax.set_aspect('equal')
ax.axis('off')

ax.set_title(
    'SPACE ADVENTURE',
    fontsize=23,
    color='#67e8f9',
    fontweight='bold',
    pad=15
)

ax.text(
    1, 3.45,
    'COMBINED 2D TRANSFORMATION',
    color='white',
    fontsize=11,
    ha='center'
)

# =====================================
# 2. BACKGROUND BINTANG
# =====================================

np.random.seed(10)

star_x = np.random.uniform(-4, 6, 80)
star_y = np.random.uniform(-3, 4, 80)

ax.scatter(
    star_x, star_y,
    s=np.random.uniform(5, 25, 80),
    color='#fef08a',
    alpha=0.8,
    zorder=1
)

# Planet
planet = patches.Circle(
    (4.2, 2.1),
    0.85,
    facecolor='#7c3aed',
    edgecolor='#c4b5fd',
    linewidth=2,
    zorder=2
)
ax.add_patch(planet)

# Cincin planet
ring = patches.Ellipse(
    (4.2, 2.1),
    2.2, 0.55,
    angle=-20,
    facecolor='none',
    edgecolor='#f0abfc',
    linewidth=5,
    zorder=3
)
ax.add_patch(ring)

# Bulan kecil
moon = patches.Circle(
    (-3, 2.3),
    0.35,
    color='#fde68a',
    zorder=2
)
ax.add_patch(moon)

# =====================================
# 3. KOORDINAT ROKET
# =====================================

parts = {}

def add_polygon(name, points, color,
                edge='white', width=2):

    obj = patches.Polygon(
        points,
        closed=True,
        facecolor=color,
        edgecolor=edge,
        linewidth=width,
        zorder=6
    )

    ax.add_patch(obj)

    parts[name] = {
        'obj': obj,
        'points': np.array(points, dtype=float)
    }


# Badan roket
add_polygon(
    'badan',
    [
        [-0.35, -0.8],
        [0.35, -0.8],
        [0.4, 0.65],
        [0, 1.25],
        [-0.4, 0.65]
    ],
    '#e2e8f0',
    '#38bdf8',
    2.5
)

# Sirip kiri
add_polygon(
    'sirip_kiri',
    [
        [-0.35, -0.35],
        [-0.85, -0.9],
        [-0.3, -0.75]
    ],
    '#ef4444'
)

# Sirip kanan
add_polygon(
    'sirip_kanan',
    [
        [0.35, -0.35],
        [0.85, -0.9],
        [0.3, -0.75]
    ],
    '#ef4444'
)

# Bagian bawah roket
add_polygon(
    'bawah',
    [
        [-0.35, -0.65],
        [0.35, -0.65],
        [0.3, -0.95],
        [-0.3, -0.95]
    ],
    '#2563eb'
)

# Jendela roket
window = patches.Circle(
    (0, 0.35),
    0.22,
    facecolor='#38bdf8',
    edgecolor='#1e3a8a',
    linewidth=3,
    zorder=8
)
ax.add_patch(window)

window_inner = patches.Circle(
    (-0.06, 0.42),
    0.06,
    color='white',
    alpha=0.8,
    zorder=9
)
ax.add_patch(window_inner)

# Detail garis roket
detail, = ax.plot(
    [-0.22, 0.22],
    [-0.25, -0.25],
    color='#facc15',
    linewidth=4,
    zorder=9
)

# =====================================
# 4. API ROKET
# =====================================

flame = patches.Polygon(
    [
        [-0.25, -0.85],
        [0, -1.6],
        [0.25, -0.85]
    ],
    facecolor='#f97316',
    edgecolor='#facc15',
    linewidth=2,
    zorder=5
)
ax.add_patch(flame)

inner_flame = patches.Polygon(
    [
        [-0.12, -0.9],
        [0, -1.35],
        [0.12, -0.9]
    ],
    facecolor='#fde047',
    edgecolor='white',
    linewidth=1,
    zorder=6
)
ax.add_patch(inner_flame)

# =====================================
# 5. INFORMASI ANIMASI
# =====================================

info = ax.text(
    -3.7, 3,
    '',
    fontsize=10,
    color='white',
    fontweight='bold',
    linespacing=1.7,
    bbox=dict(
        boxstyle='round,pad=0.7',
        facecolor='#172554',
        edgecolor='#38bdf8'
    ),
    zorder=12
)

stage = ax.text(
    1, -2.6,
    '',
    fontsize=14,
    color='#facc15',
    fontweight='bold',
    ha='center'
)

# =====================================
# 6. FUNGSI TRANSFORMASI
# =====================================

def transform(points, s, theta, dx, dy):

    S = np.array([
        [s, 0],
        [0, s]
    ])

    R = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta), np.cos(theta)]
    ])

    # Urutan: Scaling -> Rotasi -> Translasi
    result = (R @ S @ points.T).T

    result[:, 0] += dx
    result[:, 1] += dy

    return result


# =====================================
# 7. FUNGSI ANIMASI
# =====================================

def update(frame):

    # Tahap 1: Scaling
    if frame < 200:

        p = frame / 199

        s = 1 - 0.2 * p
        theta = 0
        dx = 0
        dy = 0

        stage_text = 'TAHAP 1 : SCALING'

    # Tahap 2: Rotasi
    elif frame < 400:

        p = (frame - 200) / 199

        s = 0.8
        theta = np.deg2rad(30 * p)
        dx = 0
        dy = 0

        stage_text = 'TAHAP 2 : ROTASI 30°'

    # Tahap 3: Translasi
    else:

        p = (frame - 400) / 199

        s = 0.8
        theta = np.deg2rad(30)
        dx = 3 * p
        dy = 1 * p

        stage_text = 'TAHAP 3 : TRANSLASI'

    # Posisi awal roket
    start_x = -1
    start_y = -0.3

    # Posisi transformasi
    final_x = start_x + dx
    final_y = start_y + dy

    # Transformasi badan roket
    for name, item in parts.items():

        new_points = transform(
            item['points'],
            s,
            theta,
            final_x,
            final_y
        )

        item['obj'].set_xy(new_points)

    # Transformasi jendela
    center = transform(
        np.array([[0, 0.35]]),
        s, theta, final_x, final_y
    )[0]

    window.center = center
    window.radius = 0.22 * s

    inner_center = transform(
        np.array([[-0.06, 0.42]]),
        s, theta, final_x, final_y
    )[0]

    window_inner.center = inner_center
    window_inner.radius = 0.06 * s

    # Detail garis
    line_points = transform(
        np.array([[-0.22, -0.25],
                  [0.22, -0.25]]),
        s, theta, final_x, final_y
    )

    detail.set_data(
        line_points[:, 0],
        line_points[:, 1]
    )

    # Api berkedip
    flicker = 1 + 0.2 * np.sin(frame * 0.3)

    flame_points = transform(
        np.array([
            [-0.25, -0.85],
            [0, -1.6 * flicker],
            [0.25, -0.85]
        ]),
        s, theta, final_x, final_y
    )

    flame.set_xy(flame_points)

    inner_points = transform(
        np.array([
            [-0.12, -0.9],
            [0, -1.35 * flicker],
            [0.12, -0.9]
        ]),
        s, theta, final_x, final_y
    )

    inner_flame.set_xy(inner_points)

    # Informasi
    info.set_text(
        'SPACE FLIGHT INFORMATION\n'
        '--------------------------\n'
        f'Frame       : {frame + 1}/600\n'
        f'Scaling     : {s:.2f}\n'
        f'Rotasi      : {np.rad2deg(theta):.1f}°\n'
        f'Translasi X : {dx:.2f}\n'
        f'Translasi Y : {dy:.2f}\n'
        'FPS         : 60'
    )

    stage.set_text(stage_text)

    return list(ax.patches) + [
        info, stage, detail
    ]


# =====================================
# 8. MENJALANKAN ANIMASI
# =====================================

ani = animation.FuncAnimation(
    fig,
    update,
    frames=600,
    interval=1000/60,
    blit=False,
    repeat=True
)

plt.tight_layout()

# Simpan hasil menjadi GIF
# ani.save(
#     'animasi_roket.gif',
#     writer='pillow',
#     fps=60
# )

plt.show()