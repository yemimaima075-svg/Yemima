
# CONTOH LIST DAN TUPLE DI PYTHON

print(" CONTOH LIST ")

# Membuat list
daftar_buah = ["apel", "jeruk", "mangga"]
print("List awal:", daftar_buah)

# Mengubah isi list
daftar_buah[1] = "pisang"
print("Setelah diubah:", daftar_buah)

# Menambah data
daftar_buah.append("anggur")
print("Setelah ditambah:", daftar_buah)

# Menghapus data
daftar_buah.remove("apel")
print("Setelah dihapus:", daftar_buah)

# Mengakses data
print("Buah pertama:", daftar_buah[0])


print("\n CONTOH TUPLE ")

# Membuat tuple
data_buah = ("apel", "jeruk", "mangga")
print("Tuple awal:", data_buah)

# Mengakses data tuple
print("Buah kedua:", data_buah[1])

# Percobaan mengubah tuple (akan error)
print("\nPercobaan mengubah tuple:")
try:
    data_buah[1] = "pisang"
except TypeError as e:
    print("Error:", e)


print("\n PERBANDINGAN ")

# Mengecek tipe data
print("Tipe daftar_buah:", type(daftar_buah))
print("Tipe data_buah:", type(data_buah))

# Panjang data
print("Panjang list:", len(daftar_buah))
print("Panjang tuple:", len(data_buah))


print("\n CONTOH PENGGUNAAN ")

# LIST: data yang bisa berubah
nilai = [80, 85, 90]
print("Nilai awal:", nilai)

nilai.append(95)
print("Nilai setelah ditambah:", nilai)

# TUPLE: data tetap
koordinat = (10, 20)
print("Koordinat:", koordinat)


print("\n PROGRAM SELESAI ")