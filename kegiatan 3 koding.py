# Menggunakan konversi float untuk bilangan desimal
a = float(input("Masukkan bilangan pertama: "))
b = float(input("Masukkan bilangan kedua: "))

print("\n===Hasil Operasi Float===")
# Menggunakan format %f untuk bilangan float
print("Hasil pengurangan %f dan %f adalah %f" % (a, b, a - b))
print("Hasil pembagian", a, "dan", b, "adalah", a / b)