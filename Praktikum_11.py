#Latihan 1
class mahasiswa:
    total_mahasiswa = 0

    
    def __init__(self, nama, nim, angkatan):
        self.nama = nama
        self.nim = nim
        self.angkatan = angkatan
        mahasiswa.total_mahasiswa += 1

    
    def tampilkan_biodata(self):
        print("Nama: ", self.nama)
        print("Nim: ", self.nim)
        print("Angkatan: ", self.angkatan)
        print(f"\nTotal Mahasiswa {mahasiswa.total_mahasiswa}")

#Chalvin Azyzir Rasyid
#065002600005
nama = input("Masukkan Namamu: ")
nim = input("Masukkan NIM kamu: ")
angkatan = input("Masukkan Tahun Angkatanmu: ")

mhs1 = mahasiswa(nama, nim, angkatan)
mhs1.tampilkan_biodata()

#Latihan 2

class Mahasiswa:
    def __init__(self, nama=None, nilai=None):
        
        self.__nama = nama
        self.__nilai = nilai

    
    def get_nama(self):
        return self.__nama

    def get_nilai(self):
        return self.__nilai

    
    def set_nama(self, nama):
        self.__nama = nama

    def set_nilai(self, nilai):
        self.__nilai = nilai

#Chalvin Azyzir Rasyid
#065002600005
mhs = Mahasiswa()

while True:
    print("\n===== Program OOP =====")
    print("1. Mendeklarasikan Objek")
    print("2. Menampilkan Objek")
    print("3. Merubah Nilai Objek")
    print("4. Menghapus Objek")
    print("5. Keluar Dari Program\n")

    pilihan = input("Masukkan Pilihan Berupa Angka (1/2/3/4/5): ")

    if pilihan == "1":
        nama = input("Masukkan Namamu: ")
        nilai = input("Masukkan Nilaimu: ")
        mhs.set_nama(nama)
        mhs.set_nilai(nilai)
        print("Data Berhasil Ditambahkan")

    elif pilihan == "2":
        print(f"Nama: {mhs.get_nama()}")
        print(f"Nilai: {mhs.get_nilai()}")

    elif pilihan == "3":
        ubah = input("Apa yang ingin diubah (Nama/Nilai): ")
        if ubah.lower() == "nama":
            nama_baru = input("Masukkan Nama: ")
            mhs.set_nama(nama_baru)
            print("Data Nama Berhasil Dirubah")
        elif ubah.lower() == "nilai":
            nilai_baru = input("Masukkan Nilai: ")
            mhs.set_nilai(nilai_baru)
            print("Data Nilai Berhasil Dirubah")
        else:
            print("Pilihan tidak valid!")
#Chalvin Azyzir Rasyid
#065002600005_
    elif pilihan == "4":
        mhs.set_nama(None)
        mhs.set_nilai(None)
        print("Data Berhasil Dihapus")

    elif pilihan == "5":
        print("Terima Kasih Sudah Menggunakan Program Saya")
        break

    else:
        print("Pilihan tidak valid, silakan masukkan angka 1-5.")