print("=== PROGRAM HITUNG NILAI AKHIR MAHASISWA ===")

# Mengambil input nilai dari mahasiswa (menggunakan float agar mendukung nilai desimal)
uts = float(input("Masukkan nilai UTS     : "))
uas = float(input("Masukkan nilai UAS     : "))
tugas1 = float(input("Masukkan nilai Tugas 1 : "))
tugas2 = float(input("Masukkan nilai Tugas 2 : "))
quiz = float(input("Masukkan nilai Quiz    : "))

# Menghitung nilai akhir berdasarkan bobot persentase
# UTS: 25%, UAS: 35%, Tugas 1: 20%, Tugas 2: 10%, Quiz: 10%
nilai_akhir = (uts * 0.25) + (uas * 0.35) + (tugas1 * 0.20) + (tugas2 * 0.10) + (quiz * 0.10)

print("\n============================================")
print("Hasil Perhitungan Nilai Akhir:")
print("--------------------------------------------")
print("Nilai Akhir Anda adalah: {:.2f}".format(nilai_akhir))
print("============================================")