secretWord = "python"
chance = 3

while chance > 0:
    gues = input("masukin kata rahasianya: ")
    if gues == secretWord:
        print(f"anjay jago!!!")
        break
    else:
        chance -= 1
        if chance > 0:
            print(f"Gitu doang salah kocak, kesempatan lu {chance} kali lagi ya")
        else:
            print(f"dongo jawabannya: {secretWord}")