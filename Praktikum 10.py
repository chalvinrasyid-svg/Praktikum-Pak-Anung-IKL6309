#Latihan 1
def selection_sort(data):
    n = len(data)
    for i in range(n):
        
        indeks_terkecil = i
        
        
        for j in range(i + 1, n):
            if data[j] < data[indeks_terkecil]:
                indeks_terkecil = j
                
        
        data[i], data[indeks_terkecil] = data[indeks_terkecil], data[i]
    return data

#Chalvin Azyzir Rasyid
#065002600005
def binary_search(data, target):
    kiri = 0
    kanan = len(data) - 1
    
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        
        if data[tengah] == target:
            return tengah
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
            
    return -1


angka = [87, 56, 34, 23, 89, 15, 2, 200, 28, 31]
print("List sebelum diurutkan:", angka)

angka_urut = selection_sort(angka)
print("List sesudah diurutkan:", angka_urut)

cari = int(input("Masukkan angka yang dicari: "))
hasil = binary_search(angka_urut, cari)

if hasil != -1:
    print(f"Elemen {cari} ditemukan pada indeks ke-{hasil} (urutan ke-{hasil + 1})")
else:
    print(f"Elemen {cari} tidak ditemukan dalam list.")
    

#Latihan 2
def bubble_sort_rekursif(data, n=None):
    
    if n is None:
        n = len(data)
        
    
    if n == 1:
        return data
        
    
    for i in range(n - 1):
        if data[i] > data[i + 1]:
            data[i], data[i + 1] = data[i + 1], data[i]
            
    
    return bubble_sort_rekursif(data, n - 1)

#Chalvin Azyzir Rasyid
#065002600005
angka = [87, 56, 34, 23, 89, 15, 2, 200, 28, 31]
print("List Sebelum Disorting:")
print(angka)

hasil = bubble_sort_rekursif(angka)
print("\nList Yang Sudah Disorting:")
print(hasil)