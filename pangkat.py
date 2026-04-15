def menu():
    print("\nNim Ganjil")
    print("1. A pangkat B")
    print("2. Hitung 1 - 2/3 + 5/8 - 13/21 + ...")
    print("0. keluar")

def pangkat():
    a = int(input("\nmasukan suatu bilangan bulat : "))
    b = int(input("masukan pangkat yang diinginkan : "))
    for i in range(1, b + 1):
        print(f"hasil {a} pangkat {i} adalah {a**i}")

def deret():
    n = int(input("\nMasukkan jumlah N : "))
    if n <= 0:
        print("N harus lebih besar dari 0")
        return

    hasil = 0
    tanda = 1

    pembilang = [1, 2]
    penyebut = [1, 3]

    for i in range(2, n):
        pembilang.append(pembilang[-1] + pembilang[-2])
        penyebut.append(penyebut[-1] + penyebut[-2])

    for i in range(n):
        hasil += tanda * (pembilang[i] / penyebut[i])
        tanda *= -1

    print(f"{hasil:.8f}")

while True:
    menu()
    pilihan = input("Masukkan : ")
    if pilihan == "1":
        pangkat()
    elif pilihan == "2":
        deret()
    elif pilihan == "0":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid.")
