nama = input("masukan nama anda ")
umur = int(input("masukan umur anda "))
status = input("masukan status anda ")

# print("halo perkenalkan nama saya", nama + ",",  "usia saya", umur, "dan status saya", status)

if umur < 13:
    print(f"Halo {nama}, kamu termasuk dalam kategori anak-anak")
elif umur <= 18:
    print(f"halo {nama}, kamu termasuk dalam kategori remaja")
elif umur < 60:
    print(f"halo {nama}, kamu termasuk dalam kategori dewasa")
else:
    print(f"halo {nama}, kamu tuwa")
