import matplotlib.pyplot as plt
import numpy as np

# --- 1. Algoritma DDA ---
def dda_line(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))
    if steps == 0:
        return [(x1, y1)]
    x_inc = dx / steps
    y_inc = dy / steps
    x, y = x1, y1
    pixels = []
    for _ in range(steps + 1):
        pixels.append((round(x), round(y)))
        x += x_inc
        y += y_inc
    return pixels

# --- 2. Algoritma Bresenham ---
def bresenham_line(x1, y1, x2, y2):
    pixels = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    x, y = x1, y1
    
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    
    if dx > dy:
        p = 2 * dy - dx
        pixels.append((x, y))
        for _ in range(dx):
            if p < 0:
                x += sx
                p += 2 * dy
            else:
                x += sx
                y += sy
                p += 2 * dy - 2 * dx
            pixels.append((x, y))
    else:
        p = 2 * dx - dy
        pixels.append((x, y))
        for _ in range(dy):
            if p < 0:
                y += sy
                p += 2 * dx
            else:
                x += sx
                y += sy
                p += 2 * dx - 2 * dy
            pixels.append((x, y))
    return pixels

# --- Contoh Penggunaan & Pengujian ---
x1, y1 = 2, 2
x2, y2 = 8, 5

# Jalankan DDA
pixels_dda = dda_line(x1, y1, x2, y2)
print("Koordinat Piksel DDA:", pixels_dda)

# Jalankan Bresenham
pixels_bresenham = bresenham_line(x1, y1, x2, y2)
print("Koordinat Piksel Bresenham:", pixels_bresenham)

# --- Visualisasi Hasil DDA ---
x_vals_dda, y_vals_dda = zip(*pixels_dda)
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot([x1, x2], [y1, y2], 'b--', label='Garis ideal')
plt.scatter(x_vals_dda, y_vals_dda, c='red', s=100, marker='s', label='Piksel DDA')
plt.grid(True, linestyle='--', alpha=0.5)
plt.xticks(range(0, 10))
plt.yticks(range(0, 8))
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.title('Implementasi DDA: (2,2) ke (8,5)')

# --- Visualisasi Hasil Bresenham ---
x_vals_bres, y_vals_bres = zip(*pixels_bresenham)
plt.subplot(1, 2, 2)
plt.plot([x1, x2], [y1, y2], 'b--', label='Garis ideal')
plt.scatter(x_vals_bres, y_vals_bres, c='red', s=100, marker='s', label='Piksel Bresenham')
plt.grid(True, linestyle='--', alpha=0.5)
plt.xticks(range(0, 10))
plt.yticks(range(0, 8))
plt.xlabel('X')
plt.ylabel('Y')
plt.legend()
plt.title('Implementasi Bresenham: (2,2) ke (8,5)')

plt.tight_layout()
plt.show()