import math
phi = (1 + math.sqrt(5)) / 2

print(f"=======Bangun Datar=======")

print(f"Pilih bangun datar yg ingin dihitung: ")
print(f"1. Persegi Panjang")
print(f"2. Persegi")
print(f"3. Lingkaran")
print(f"4. Segitiga")
bangunDatar = input("Silahkan pilih (1-4): ")

print(f"Pilih apa yang mau dihitung: ")
print(f"1. Luas")
print(f"2. Keliling")
hitung = input("Silahkan Pilih (1/2): ")

while True:
    if bangunDatar == "1":
        
        if hitung == "1":
            panjang = int(input("Masukan Panjang: "))
            lebar = int(input("Masukan lebar: "))
            Luas = panjang * lebar
            print(f"Luas Persegi Panjang adalah: {Luas}")
        elif hitung == "2":
            panjang = int(input("Masukan Panjang: "))
            lebar = int(input("Masukan lebar: "))
            keliling = (panjang + lebar) * 2
            print(f"Keliling Persegi Panjang adalah: {keliling}")
        else:
            print(f"jangan ngaco!")

    elif bangunDatar == "2":

        if hitung == "1":
            sisi = int(input("Masukan Sisi: "))
            Luas = sisi * sisi
            print(f"Luas Persegi adalah: {Luas}")
        elif hitung == "2":
            sisi = int(input("Masukan Sisi: "))
            keliling = sisi*4
            print(f"Luas Persegi adalah: {keliling}")
        else:
            print(f"jangan ngaco!")
    
    elif bangunDatar == "3":

        if hitung == "1":
            r = int(input("Masukan Luas : "))
            luas = phi * r^2
            print(f"Luas Lingkaran: {luas}")
        elif hitung == "2":
            r = int(input("Masukan Luas : "))
            keliling = 2 * phi * r
            print(f"Keliling Lingkaran adalah: {keliling}")
        else:
            print(f"jangan ngaco!")
    
    elif bangunDatar == "4":

        if hitung == "1":
            alas = int(input("Masukan Alas: "))
            tinggi = int(input("Masukan tinggi: "))
            luas = 1/2 * alas * tinggi
            print(f"Luas Segitiga: {luas}")
        elif hitung == "2":
            sisi1 = int(input("Masukan sisi 1: "))
            sisi2 = int(input("Masukan sisi 2: "))
            sisi3 = int(input("Masukan sisi 3: "))
            keliling = sisi1 * sisi2 * sisi3
            print(f"Keliling Segitiga: {keliling}")
        else:
            print(f"jangan ngaco!")
    else:
        print(f"ga ada jangan ngaco!")

    lanjut = input("lanjut atau udah? (y/n): ")
    if lanjut != "y":
        break
 


