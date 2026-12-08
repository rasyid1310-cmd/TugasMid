# NIM  : 22615100
# Nama : Abdur Rasyid
# Soal 5 - Arsip Peserta Praktikum

NAMA_FILE = "peserta_praktikum.txt"


def arsip(peserta_awal, peserta_baru):
    # Susun teks awal: satu nama per baris, termasuk '\n' setelah nama terakhir
    teks_awal = "\n".join(peserta_awal) + "\n"

    # Tulis dengan mode 'w'
    with open(NAMA_FILE, "w", encoding="utf-8") as f:
        f.write(teks_awal)

    # Tambahkan dengan mode 'a'
    with open(NAMA_FILE, "a", encoding="utf-8") as f:
        f.write(peserta_baru + "\n")

    # Baca dengan mode 'r'
    with open(NAMA_FILE, "r", encoding="utf-8") as f:
        isi = f.read()

    print(isi, end="")


print("=== Uji A ===")
arsip(["Ayu", "Budi", "Citra"], "Dinda")

print("\n=== Uji B ===")
arsip(["Eko", "Fani", "Gilang"], "Hana")