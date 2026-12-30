# ==========================================
# UAS PEMROGRAMAN DASAR
# Program Menghitung Nilai Akhir Mahasiswa
# ==========================================

# 1. VARIABEL
print("====================================")
print(" PROGRAM MENGHITUNG NILAI MAHASISWA")
print("====================================")

# 2. INPUT DATA DARI PENGGUNA
nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan NIM: ")

tugas = float(input("Masukkan nilai tugas: "))
uts = float(input("Masukkan nilai UTS: "))
uas = float(input("Masukkan nilai UAS: "))
kehadiran = float(input("Masukkan persentase kehadiran: "))

# 3. OPERASI ARITMATIKA
# Bobot tugas 30%, UTS 30%, UAS 40%

nilai_akhir = (tugas * 0.30) + (uts * 0.30) + (uas * 0.40)

# 4. KOMPARASI
nilai_memenuhi = nilai_akhir >= 60
kehadiran_memenuhi = kehadiran >= 75

# 5. LOGIKA BOOLEAN
lulus = nilai_memenuhi and kehadiran_memenuhi

# MENAMPILKAN HASIL
print("\n====================================")
print("          HASIL NILAI")
print("====================================")

print("Nama Mahasiswa :", nama)
print("NIM            :", nim)
print("Nilai Tugas    :", tugas)
print("Nilai UTS      :", uts)
print("Nilai UAS      :", uas)
print("Kehadiran      :", kehadiran, "%")
print("Nilai Akhir    :", nilai_akhir)

# 6. IF, ELIF, ELSE
if nilai_akhir >= 85:
    grade = "A"
elif nilai_akhir >= 75:
    grade = "B"
elif nilai_akhir >= 65:
    grade = "C"
elif nilai_akhir >= 60:
    grade = "D"
else:
    grade = "E"

print("Grade          :", grade)

# Menentukan kelulusan
if lulus:
    print("Status         : LULUS")
else:
    print("Status         : TIDAK LULUS")

print("====================================")
print("       PROGRAM SELESAI")
print("====================================")