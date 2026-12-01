
import matplotlib.pyplot as plt

# Titik awal dan titik akhir
x1, y1 = 2, 3
x2, y2 = 10, 9

# Menghitung delta
dx = x2 - x1
dy = y2 - y1

# Menghitung steps
steps = max(abs(dx), abs(dy))

# Menghitung increment
x_inc = dx / steps
y_inc = dy / steps

# Koordinat awal
x = float(x1)
y = float(y1)

# Menyimpan koordinat piksel
x_points = []
y_points = []

print("KUIS 1: PERHITUNGAN MANUAL DDA")
print("Titik awal:", (x1, y1))
print("Titik akhir:", (x2, y2))
print("Delta X:", dx)
print("Delta Y:", dy)
print("Steps:", steps)
print("X increment:", x_inc)
print("Y increment:", y_inc)
print("\nHasil Koordinat Piksel:")

for i in range(steps + 1):
    # Pembulatan setengah ke atas
    px = int(x + 0.5)
    py = int(y + 0.5)

    x_points.append(px)
    y_points.append(py)

    print(f"Step {i}: ({px},{py})")

    x += x_inc
    y += y_inc

# Menggambar grafik
plt.figure(figsize=(8, 6))
plt.plot(x_points, y_points, 'ro-', label='Garis DDA')

for px, py in zip(x_points, y_points):
    plt.text(px + 0.1, py + 0.1, f"({px},{py})")

plt.title("Grafik Garis DDA")
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y")
plt.xticks(range(0, 12))
plt.yticks(range(0, 12))
plt.xlim(1, 11)
plt.ylim(2, 10)
plt.grid(True)
plt.legend()
plt.show()
