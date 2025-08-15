import random

secretNumber = random.randint(1, 10)
chance = 3

while chance > 0:
    gues = int(input("tebak angka 1-10 : "))

    if gues == secretNumber:
        print(f"anjay jago")
        break
    else:
        chance -= 1
        if chance > 0:
            print(f"salah kocag, tebak yg bener! sisa tebakan : {chance}")
        else:
            print(f"kocak main ginian doang ga bisa, angka yg bener tu {secretNumber}")
