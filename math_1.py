print("Kalkulator Sederhana")
    
while True:

    angka1 = float(input("masukan angka Pertama: "))
    operator = input("masukan operator matematika +, -, *, /:  ")
    angka2 = float(input("masukan angka Kedua: "))

    if operator == "+":
        hasil = angka1 + angka2
    elif operator == "-":
        hasil = angka1 - angka2
    elif operator == "*":
        hasil = angka1 * angka2
    elif operator == "/":
        if angka2 != 0:
            hasil = angka1 / angka2
        else:
            hasil = print(f"Error: Pembagian dengan Nol!")
    else:
        hasil = print(f"Operator matematika tidak sesuai (anomali)")
    
    print(f"hasil : {hasil}")

    lanjut = input("Hitung lagi? (y/n): ")
    if lanjut != "y":
        break
