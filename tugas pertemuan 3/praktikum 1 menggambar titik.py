
import matplotlib.pyplot as plt

# Daftar titik: (x, y, label, warna)
titik = [
    (1, 2, 'A', 'red'),
    (3, 4, 'B', 'blue'),
    (5, 1, 'C', 'green'),
    (4, 3, 'D', 'orange'),
    (2, 5, 'E', 'purple')
]

# Pisahkan koordinat dan label
x = [t[0] for t in titik]
y = [t[1] for t in titik]
label = [t[2] for t in titik]
warna = [t[3] for t in titik]

# Gambar titik
plt.figure(figsize=(6, 5))
plt.scatter(x, y, c=warna, s=100)

# Tambahkan label koordinat dan nama titik
for (x_i, y_i, label_i) in zip(x, y, label):
    plt.annotate(
        f'{label_i}({x_i}, {y_i})',
        (x_i, y_i),
        textcoords="offset points",
        xytext=(5, 5),
        fontsize=10
    )

# Atur tampilan grafik
plt.xlim(0, 6)
plt.ylim(0, 6)
plt.xticks(range(0, 7, 1))
plt.yticks(range(0, 7, 1))
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Visualisasi Beberapa Titik pada Bidang Koordinat')
plt.grid(True, linestyle='--', alpha=0.7)

# Tampilkan grafik
plt.show()
