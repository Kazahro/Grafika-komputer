import matplotlib.pyplot as plt
import matplotlib.patches as patches

def buat_rumah():
    # Membuat figure dan axis dengan ukuran kanvas
    fig, ax = plt.subplots(figsize=(8, 6))

    # --- 1. BADAN RUMAH ---
    badan = patches.Rectangle((2, 0), 6, 3.7, edgecolor='black', facecolor='white', linewidth=2)
    ax.add_patch(badan)

    # --- 2. ATAP RUMAH ---
    # Lapisan luar atap (warna gelap)
    atap_luar = patches.Polygon([[1, 3.8], [5, 7], [9, 3.8]], closed=True, edgecolor='black', facecolor='#8B0000', linewidth=2)
    ax.add_patch(atap_luar)
    
    # Lapisan dalam atap (warna terang)
    atap_dalam = patches.Polygon([[1.5, 3.8], [5, 6.4], [8.5, 3.8]], closed=True, edgecolor='black', facecolor='#B22222', linewidth=2)
    ax.add_patch(atap_dalam)

    # --- 3. CEROBONG ASAP ---
    cerobong = patches.Rectangle((7, 5.2), 0.7, 1.3, edgecolor='black', facecolor='#8B0000', linewidth=2)
    tutup_cerobong = patches.Rectangle((6.8, 6.4), 1.1, 0.3, edgecolor='black', facecolor='white', linewidth=2)
    ax.add_patch(cerobong)
    ax.add_patch(tutup_cerobong)

    # --- 4. PINTU & GAGANGNYA ---
    pintu = patches.Rectangle((4.3, 0), 1.3, 2.4, edgecolor='black', facecolor='#8B0000', linewidth=2)
    gagang_pintu = patches.Circle((4.5, 1), 0.1, edgecolor='black', facecolor='yellow', linewidth=1)
    ax.add_patch(pintu)
    ax.add_patch(gagang_pintu)

    # --- 5. JENDELA ---
    # Fungsi bantu untuk menggambar jendela dengan bingkai silang
    def tambah_jendela(x, y, w, h):
        jendela = patches.Rectangle((x, y), w, h, edgecolor='black', facecolor='yellow', linewidth=2)
        ax.add_patch(jendela)
        # Garis silang horizontal & vertikal
        ax.plot([x, x + w], [y + h/2, y + h/2], color='black', linewidth=1.5)
        ax.plot([x + w/2, x + w/2], [y, y + h], color='black', linewidth=1.5)

    # Jendela Kiri Bawah
    tambah_jendela(2.3, 1.4, 1.3, 1.3)
    # Jendela Kanan Bawah
    tambah_jendela(6.4, 1.4, 1.3, 1.3)
    # Jendela Atas (Loteng)
    tambah_jendela(4.3, 4.0, 1.3, 1.2)

    # --- 6. PENGATURAN SUMBU & TAMPILAN ---
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-0.5, 8.5)
    ax.set_xticks(range(0, 11))
    ax.set_yticks(range(0, 9))
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.set_aspect('equal')

    # Label Sumbu X dan Y
    ax.annotate('', xy=(10.5, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
    ax.annotate('', xy=(0, 8.5), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color='black', lw=1.5))
    ax.text(10.6, 0, 'X', fontsize=12, fontweight='bold', verticalalignment='center')
    ax.text(0.3, 8.4, 'Y', fontsize=12, fontweight='bold', horizontalalignment='center')

    plt.title("Visualisasi Objek Rumah dari Koordinat (Grafika Komputer)", fontsize=12, fontweight='bold')
    plt.show()

# Jalankan program
if __name__ == "__main__":
    buat_rumah()