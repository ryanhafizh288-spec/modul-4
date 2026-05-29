# Konversi input langsung ke integer
a = int(input("Masukkan bilangan pertama: "))
b = int(input("Masukkan bilangan kedua: "))

print("\n===Hasil Operasi===")
# Menggunakan format string %d untuk integer
print("Hasil penjumlahan %d dan %d adalah %d" % (a, b, a + b))
print("Hasil perkalian", a, "dan", b, "adalah", a * b)