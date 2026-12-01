import matplotlib.pyplot as plt
import matplotlib.animation as animation
import matplotlib.patches as patches
import numpy as np

# =====================================
# 1. MEMBUAT CANVAS
# =====================================

fig, ax = plt.subplots(figsize=(12, 7))

fig.patch.set_facecolor('#dbeafe')
ax.set_facecolor('#87ceeb')

ax.set_xlim(-6, 6)
ax.set_ylim(-3, 3.5)
ax.set_aspect('equal')
ax.axis('off')

ax.set_title(
    'SKY ADVENTURE',
    fontsize=23,
    fontweight='bold',
    color='#075985',
    pad=20
)

ax.text(
    0, 3.05,
    '2D AIRPLANE ANIMATION',
    fontsize=11,
    color='#0369a1',
    ha='center',
    fontweight='bold'
)

# =====================================
# 2. BACKGROUND LANGIT
# =====================================

gradient = np.linspace(0, 1, 300).reshape(-1, 1)

top = np.array([0.35, 0.75, 0.98])
bottom = np.array([0.85, 0.95, 1.00])

sky = (
    bottom[None, None, :] * gradient[:, :, None]
    + top[None, None, :] * (1 - gradient[:, :, None])
)

sky = np.repeat(sky, 300, axis=1)

ax.imshow(
    sky,
    extent=[-6, 6, -3, 3.5],
    aspect='auto',
    zorder=0
)

# Matahari
sun = patches.Circle(
    (4.5, 2.3),
    0.55,
    facecolor='#fde047',
    edgecolor='#f59e0b',
    linewidth=3,
    zorder=1
)
ax.add_patch(sun)

# Sinar matahari
for angle in np.arange(0, 360, 45):
    a = np.deg2rad(angle)

    ax.plot(
        [
            4.5 + 0.7*np.cos(a),
            4.5 + 0.9*np.cos(a)
        ],
        [
            2.3 + 0.7*np.sin(a),
            2.3 + 0.9*np.sin(a)
        ],
        color='#facc15',
        linewidth=3,
        zorder=1
    )

# =====================================
# 3. MEMBUAT AWAN
# =====================================

clouds = []

cloud_positions = [
    (-4, 1.8),
    (-1, 2.4),
    (2, 1.6),
    (5, 0.9)
]

for cx, cy in cloud_positions:

    parts = []

    for dx, dy, radius in [
        (0, 0, 0.35),
        (0.35, 0.15, 0.45),
        (0.75, 0, 0.35),
        (0.4, -0.1, 0.30)
    ]:

        cloud = patches.Circle(
            (cx + dx, cy + dy),
            radius,
            facecolor='white',
            edgecolor='#e0f2fe',
            linewidth=1.5,
            zorder=2
        )

        ax.add_patch(cloud)
        parts.append(cloud)

    clouds.append({
        'parts': parts,
        'x': cx,
        'y': cy
    })

# =====================================
# 4. MEMBUAT PESAWAT
# =====================================

# Semua titik menggunakan koordinat lokal
# dengan pusat pesawat di (0,0)

parts = {}

def add_plane_part(name, points, color,
                   edge='white', width=2):

    polygon = patches.Polygon(
        points,
        closed=True,
        facecolor=color,
        edgecolor=edge,
        linewidth=width,
        zorder=6
    )

    ax.add_patch(polygon)
    parts[name] = (polygon, np.array(points, dtype=float))


# Sayap belakang
add_plane_part(
    'sayap_belakang',
    [
        [-0.6, 0],
        [0.2, -1.0],
        [0.8, -1.0],
        [0.4, 0]
    ],
    '#2563eb'
)

# Ekor horizontal
add_plane_part(
    'ekor',
    [
        [-1.7, 0],
        [-1.1, -0.55],
        [-0.7, -0.55],
        [-1.0, 0]
    ],
    '#f97316'
)

# Ekor vertikal
add_plane_part(
    'ekor_atas',
    [
        [-1.65, 0.15],
        [-1.3, 0.85],
        [-0.95, 0.85],
        [-1.1, 0.15]
    ],
    '#ef4444'
)

# Badan pesawat
add_plane_part(
    'badan',
    [
        [-1.9, -0.22],
        [-1.7, -0.3],
        [1.35, -0.3],
        [1.85, 0],
        [1.35, 0.3],
        [-1.7, 0.3],
        [-1.9, 0.22]
    ],
    '#f8fafc',
    '#1e40af',
    2.5
)

# Sayap utama
add_plane_part(
    'sayap_utama',
    [
        [-0.65, 0.12],
        [0.25, 1.0],
        [0.85, 1.0],
        [0.35, 0.12]
    ],
    '#f97316',
    '#c2410c'
)

# Kokpit
add_plane_part(
    'kokpit',
    [
        [0.75, 0.12],
        [1.15, 0.12],
        [1.48, 0],
        [1.15, -0.12],
        [0.75, -0.12]
    ],
    '#38bdf8',
    '#075985',
    1.5
)

# Jendela pesawat
windows = []

for wx in [-1.15, -0.65, -0.15, 0.35]:

    window = patches.Circle(
        (wx, 0.12),
        0.105,
        facecolor='#38bdf8',
        edgecolor='#075985',
        linewidth=1.5,
        zorder=8
    )

    ax.add_patch(window)
    windows.append((window, wx, 0.12))

# Garis dekorasi badan pesawat
decoration, = ax.plot(
    [], [],
    color='#2563eb',
    linewidth=3,
    zorder=9
)

# =====================================
# 5. BALING-BALING PESAWAT
# =====================================

propeller, = ax.plot(
    [], [],
    color='#ef4444',
    linewidth=5,
    solid_capstyle='round',
    zorder=10
)

propeller2, = ax.plot(
    [], [],
    color='#f97316',
    linewidth=5,
    solid_capstyle='round',
    zorder=10
)

hub = patches.Circle(
    (0, 0),
    0.09,
    facecolor='#facc15',
    edgecolor='#92400e',
    linewidth=1.5,
    zorder=11
)
ax.add_patch(hub)

# =====================================
# 6. INFORMASI ANIMASI
# =====================================

info = ax.text(
    -5.5, 2.4,
    '',
    fontsize=10,
    color='#075985',
    fontweight='bold',
    linespacing=1.6,
    bbox=dict(
        boxstyle='round,pad=0.6',
        facecolor='white',
        edgecolor='#38bdf8',
        alpha=0.9
    ),
    zorder=15
)

# Jejak pesawat
trail, = ax.plot(
    [], [],
    linestyle='--',
    color='white',
    linewidth=2,
    alpha=0.8,
    zorder=4
)

# =====================================
# 7. FUNGSI TRANSFORMASI
# =====================================

def transform(points, scale, theta, dx, dy):

    S = np.array([
        [scale, 0],
        [0, scale]
    ])

    R = np.array([
        [np.cos(theta), -np.sin(theta)],
        [np.sin(theta), np.cos(theta)]
    ])

    result = (R @ S @ points.T).T

    result[:, 0] += dx
    result[:, 1] += dy

    return result


# =====================================
# 8. FUNGSI ANIMASI
# =====================================

def update(frame):

    progress = frame / 299

    # Translasi pesawat
    dx = -3.8 + progress * 7.6

    # Gerakan naik turun
    dy = 0.15 * np.sin(frame * 0.07)

    # Rotasi kecil
    theta = np.deg2rad(
        5 * np.sin(frame * 0.04)
    )

    # Scaling
    scale = 1 + 0.04 * np.sin(frame * 0.05)

    # Menggerakkan seluruh bagian pesawat
    for name, (polygon, original) in parts.items():

        new_points = transform(
            original, scale, theta, dx, dy
        )

        polygon.set_xy(new_points)

    # Menggerakkan jendela
    for window, wx, wy in windows:

        position = transform(
            np.array([[wx, wy]]),
            scale, theta, dx, dy
        )[0]

        window.center = position
        window.radius = 0.105 * scale

    # Garis dekorasi pesawat
    line_points = transform(
        np.array([[-1.2, -0.12], [0.9, -0.12]]),
        scale, theta, dx, dy
    )

    decoration.set_data(
        line_points[:, 0],
        line_points[:, 1]
    )

    # Baling-baling berputar
    center = transform(
        np.array([[1.82, 0]]),
        scale, theta, dx, dy
    )[0]

    angle = frame * 0.65

    for line, a in [
        (propeller, angle),
        (propeller2, angle + np.pi/2)
    ]:

        end1 = np.array([
            center[0] - 0.35*np.cos(a),
            center[1] - 0.35*np.sin(a)
        ])

        end2 = np.array([
            center[0] + 0.35*np.cos(a),
            center[1] + 0.35*np.sin(a)
        ])

        line.set_data(
            [end1[0], end2[0]],
            [end1[1], end2[1]]
        )

    hub.center = center

    # Awan bergerak
    for cloud in clouds:

        cloud_x = (
            cloud['x'] - frame * 0.012
        )

        if cloud_x < -6:
            cloud_x = 6

        for i, part in enumerate(cloud['parts']):

            offsets = [
                (0, 0),
                (0.35, 0.15),
                (0.75, 0),
                (0.4, -0.1)
            ]

            ox, oy = offsets[i]

            part.center = (
                cloud_x + ox,
                cloud['y'] + oy
            )

    # Jejak pesawat
    trail.set_data(
        [dx - 3, dx - 1.8],
        [dy - 0.2, dy - 0.2]
    )

    # Informasi
    info.set_text(
        'FLIGHT INFORMATION\n'
        '----------------------\n'
        f'Frame      : {frame + 1}/300\n'
        f'Translasi  : {dx:.2f}\n'
        f'Rotasi     : {np.rad2deg(theta):.1f}°\n'
        f'Scaling    : {scale:.2f}x'
    )

    return (
        list(ax.patches)
        + [propeller, propeller2, decoration, trail, info]
    )


# =====================================
# 9. MENJALANKAN ANIMASI
# =====================================

ani = animation.FuncAnimation(
    fig,
    update,
    frames=300,
    interval=1000/30,
    blit=False,
    repeat=True
)

plt.tight_layout()

# Simpan menjadi GIF jika diperlukan
# ani.save('pesawat_terbang.gif',
#          writer='pillow', fps=30)

plt.show()