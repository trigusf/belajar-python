chance = 0
while chance < 3:
    print(f"percobaan ke-{chance + 1}")
    username = input("masukan username anda: ")
    password = input("masukan password anda: ")
    if username == "admin" and password == "1234":
        print(f"login berhasil, selamat datang {username}")
        break
    else:
        chance += 1
        sisa = 3 - chance
        if sisa > 0:
            print(f"login gagal, sisa percobaan : {sisa}")
        else:
            print(f"anda sudah 3 kali gagal, akun anda terkunci")