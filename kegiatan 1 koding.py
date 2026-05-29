# Mengambil input string dari pengguna
nama = input("Ryan Hafizh Iaquinta: ")
nim = input("1202505038: ")
prodi = input("elektromedis: ")

print("\n===Data Mahasiswa===")
print("Nama =", nama)
print("NIM =", nim)
print("Program Studi =", prodi)
print(" ")

# Memformat output menggunakan format string lama (%)
print("Selamat Datang %s, dengan NIM %s" % (nama, nim))
print("Anda merupakan mahasiswa program studi %s dengan NIM %s" % (prodi, nim))