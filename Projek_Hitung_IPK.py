import os
import string
import random

Data_Mahasiswa = {}
def sks3(n):
    bobot = {
        "A": 12,
        "A-": 11.25,
        "B+": 10.5,
        "B": 9.75,
        "B-": 9,
        "C+": 8.25,
        "C": 7.5,
        "C-": 6.75,
        "TL": 0
    }
    return bobot.get(n, 0)

def sks2(n):
    bobot = {
        "A": 8,
        "A-": 7.5,
        "B+": 7,
        "B": 6.5,
        "B-": 6,
        "C+": 5.5,
        "C": 5,
        "C-": 4.5,
        "TL": 0
    }
    return bobot.get(n, 0)


    
while True:
    os.system("cls")
    print("SELAMAT MENGISI")
    print("="*32)

    Mahasiswa = {}
    Mahasiswa["nama"] = input("Nama: ")
    Mahasiswa["nim"]  = input("NIM : ")

    list_mk = []
    total_sks = 0
    total_nilai = 0

    while True:
        mk = input("Nama Matkul: ")
        
        sks  = int(input("Banyak sks  : "))
        
        nilai = input("Nilai       : ").upper()
        if sks  == 3:
            nilai = sks3(nilai )
        elif sks  == 2:
            nilai = sks2(nilai )
        total_nilai += nilai  
        total_sks   += sks 
        mk_nilai = [mk,sks,nilai]
        list_mk.append(mk_nilai)
        print(f"\n{'NAMA':<15}{'NIM':<15}")
        print("="*30)
        print(f"{Mahasiswa['nama']:<15}{Mahasiswa['nim']:<15}")
        print("="*30)
        print(f"{'MATAKULIAH':<15}{'SKS':^5}{'NILAI':>8}")
        print("="*30)
        for mk_item in list_mk:
            print(f"{mk_item[0]:<15}{mk_item[1]:^5}{mk_item[2]:>8}")

        a = input("\nTAMBAH: ")
        if a.upper() == "TIDAK":
                break      
    
    
    Mahasiswa["matkul"] = list_mk
    Mahasiswa["ipk"] = total_nilai / total_sks if total_sks else 0

    # Buat key acak baru
    kode = "".join(random.choice(string.ascii_uppercase) for _ in range(6))

    Data_Mahasiswa[kode] = Mahasiswa.copy()

    # Tampilkan tabel data
    print(f"\n{'KODE':<6}|{'NAMA':^6}|{'NIM':^10}|{'IPK':>4}")
    print("="*32)
    for k, mhs in Data_Mahasiswa.items():
        print(f"{k:<6}|{mhs['nama']:>6}|{mhs['nim']:^10}|{mhs['ipk']:>4.2f}")

    a = input("\nTambah mahasiswa lain? (ya/tidak): ")
    if a.lower() == "tidak":
        break
