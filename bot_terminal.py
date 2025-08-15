import time #import time untuk ngasi waktu kaya delay di bawah

def slow_type(text, delay=0.05): #slow_type itu nama function yang kita buat
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


print("==== TERMINAL GILA v1.0 ====")

while True:
    user_input = input("You: ").lower()

    if "hack" in user_input:
        slow_type("AI: Hacking bukan hanya tentang alat, tapi tentang mindset.")
    elif "hello" in user_input or "hai" in user_input:
        slow_type("AI: Halo juga, Apa yang ingin kamu pelajari hari ini?")
    elif "exit" in user_input:
        slow_type("AI: Sistem akan ditutup... Sampai jumpa.")
        break
    else:
        slow_type("AI: maaf saya belum paham maksud anda...")

        