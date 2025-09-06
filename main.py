from utils import konversi_suhu

print("=== Konversi Satuan Suhu ===")
dari = input("Masukkan satuan asal (C/F/K): ")
ke = input("Masukkan satuan tujuan (C/F/K): ")

try:
    nilai = float(input("Masukkan nilai suhu: "))
    hasil = konversi_suhu(nilai, dari, ke)
    print(f"Hasil konversi: {hasil} {ke.upper()}")
except ValueError:
    print("Error: Nilai suhu harus berupa angka.")
