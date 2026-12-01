
import matplotlib.pyplot as plt

# Titik awal dan titik akhir
x1, y1 = 2, 3
x2, y2 = 10, 9

# Menghitung delta
dx = abs(x2 - x1)
dy = abs(y2 - y1)

# Menentukan arah
sx = 1 if x1 < x2 else -1
sy = 1 if y1 < y2 else -1

# Parameter keputusan awal
p = 2 * dy - dx

# Koordinat awal
x, y = x1, y1

# Menyimpan koordinat piksel
x_points = []
y_points = []

print("KUIS 2: ALGORITMA BRESENHAM")
print("Titik awal:", (x1, y1))
print("Titik akhir:", (x2, y2))
print("Delta X:", dx)
print("Delta Y:", dy)
print("Parameter awal:", p)
print("\nHasil Koordinat Piksel:")

while True:
    x_points.append(x)
    y_points.append(y)
    print(f"({x},{y})")

    if x == x2 and y == y2:
        break

    x += sx

    if p < 0:
        p += 2 * dy
    else:
        y += sy
        p += 2 * dy - 2 * dx

# Menggambar grafik
plt.figure(figsize=(8, 6))
plt.plot(x_points, y_points, 'bo-', label='Garis Bresenham')

for px, py in zip(x_points, y_points):
    plt.text(px + 0.1, py + 0.1, f"({px},{py})")

plt.title("Grafik Garis Bresenham")
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y")
plt.xticks(range(0, 12))
plt.yticks(range(0, 12))
plt.xlim(1, 11)
plt.ylim(2, 10)
plt.grid(True)
plt.legend()
plt.show()
