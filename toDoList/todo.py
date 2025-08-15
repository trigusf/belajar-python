todo_file = "todo.txt"

def loadTask():
    try:
        with open(todo_file, "r") as file:
            tasks = file.read().splitines()
    except FileNotFoundError:
        tasks = []
    return tasks

def saveTask(tasks):
    with open(todo_file, "w") as file:
        for task in tasks:
            file.write(task + "\n")

while True:

    print("\n=== To-Do List ===")
    print("1. Lihat daftar tugas")
    print("2. Tambah tugas")
    print("3. Hapus tugas")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    tasks = loadTask()

    if pilihan == "1":
        if not tasks:
            print("Belum ada tugas.")
        else:
            for i, task in enumerate(task, start=1):
                print(f"{i}. {task}")
    elif pilihan == "2":
        taskBaru = input("Masukkan tugas baru: ")
        tasks.append(taskBaru)
        saveTask(tasks)
        print("Tugas berhasil ditambahkan.")
    elif pilihan == "3":
        if not tasks:
            print("Belum ada tugas untuk dihapus.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            index = int(input("pilih nomor tugas yang mau dihapus: ")) - 1
            if 0 < index < len(tasks):
                tugasDihapus = tasks.pop(index)
                saveTask(tasks)
                print(f"Tugas '{tugasDihapus}' Dihapus")
            else:
                print("Nomor tugas tidak valid.")
    elif pilihan == "4":
        print("keluar dari program")
        break
    else:
        print("pilihan tidak valid, coba lagi")
