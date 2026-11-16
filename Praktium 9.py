#Chalvin Azyzir Rasyid 
#065002600005
#Latihan 1
def tulis_biodata():
    data = [
        f"Nama: {input('Masukkan Nama mu: ')}\n",
        f"Umur: {input('Masukkan Umur mu: ')}\n",
        f"Alamat: {input('Masukkan Alamatmu: ')}\n",
        f"Email: {input('Masukkan Emailmu: ')}\n",
        f"Dosen Wali: {input('Masukkan Dosen Walimu: ')}\n"
    ]
    
    with open("Biodata.txt", "w") as file:
        file.writelines(data)


def baca_biodata():
    print("\nBerikut Ini Data Kamu")
    with open("Biodata.txt", "r") as file:
        print(file.read(), end="")


tulis_biodata()
baca_biodata()

#Chalvin Azyzir Rasyid 
#065002600005
#Latihan 2
def buat_file():
    nama_file = input("Masukkan Nama File: ")
    data = [
        f"Nama: {input('Masukkan Namamu: ')}\n",
        f"NIM: {input('Masukkan NIM kamu: ')}\n",
        f"Angkatan: {input('Masukkan tahun angkatanmu: ')}\n"
    ]
    with open(f"{nama_file}.txt", "w") as file:
        file.writelines(data)
    print("\nFile Berhasil Dibuat\n")

def baca_file():
    nama_file = input("Masukkan Nama File: ")
    try:
        with open(f"{nama_file}.txt", "r") as file:
            print("\n" + file.read())
    except FileNotFoundError:
        print("\nFile tidak ditemukan!\n")

def tambah_file():
    nama_file = input("Masukkan Nama File: ")
    data = [
        f"Nama Sahabat: {input('Masukkan Nama Sahabatmu: ')}\n",
        f"Catatan: {input('Masukkan Catatan Tambahan kamu: ')}\n"
    ]
    with open(f"{nama_file}.txt", "a") as file:
        file.writelines(data)
    print("\nData Berhasil Ditambahkan\n")


while True:
    print("===== Program File Handling =====")
    print("1. Membuat dan Menulis File\n2. Membaca File\n3. Menambahkan Text Pada File\n4. Keluar Dari Program\n")
    
    pilihan = input("Masukkan Pilihan Berupa Angka (1/2/3/4): ")
    
    if pilihan == '1': buat_file()
    elif pilihan == '2': baca_file()
    elif pilihan == '3': tambah_file()
    elif pilihan == '4':
        print("Terima Kasih Sudah Menggunakan Program Saya")
        break
    else:
        print("Pilihan tidak valid, silakan coba lagi.\n")