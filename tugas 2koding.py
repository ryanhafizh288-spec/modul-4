print("=== FORM INPUT DATA PASIEN BARU ===")

# Mengambil 5 jenis data inputan pasien
no_rm = input("1. Nomor Rekam Medis (RM) : ")
nama_pasien = input("2. Nama Lengkap Pasien    : ")
usia_pasien = input("3. Usia Pasien (Tahun)    : ")
jenis_kelamin = input("4. Jenis Kelamin (L/P)    : ")
keluhan_utama = input("5. Keluhan Utama Pasien   : ")

print("\n============================================")
print("             DATA PASIEN TERCATAT           ")
print("============================================")
# Menampilkan kembali data yang telah diinputkan
print("No. Rekam Medis : {}".format(no_rm))
print("Nama Pasien     : {}".format(nama_pasien))
print("Usia            : {} Tahun".format(usia_pasien))
print("Jenis Kelamin   : {}".format(jenis_kelamin))
print("Keluhan Utama   : {}".format(keluhan_utama))
print("============================================")