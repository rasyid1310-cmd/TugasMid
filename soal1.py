# NIM  : 22615100
# Nama : Abdur Rasyid
# Soal 1 - Kartu Peserta Praktikum

def buat_kartu(nama, nim, kelas):
    nama = nama.strip().title()
    kelas = kelas.strip().upper()
    kode = kelas + "-" + nim[-3:]

    print(f"{'Nama':<7}: {nama}")
    print(f"{'NIM':<7}: {nim}")
    print(f"{'Kelas':<7}: {kelas}")
    print(f"{'Kode':<7}: {kode}")


# Uji A
print("=== Uji A ===")
buat_kartu(" abdur rasyid ", "22615100", " sti-a ")

# Uji B
print("\n=== Uji B ===")
buat_kartu(" aBDUR rASYID ", "22615100", " sti-b ")