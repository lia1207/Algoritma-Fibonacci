def menu():
    while True:
        print("251011700728")
        print("1. Fibonacci")
        print("2. Perkalian")
        print("0. Exit")

        pilih = input("Masukkan pilihan: ")

        if pilih == "1":
            jumlah = int(input("Jumlah suku: "))

            if jumlah <= 0:
                print("Harus angka positif")
            else:
                a = 1
                b = 1
                hasil = []

                for i in range(jumlah):
                    hasil.append(str(a))
                    c = a + b
                    a = b
                    b = c

                print("Hasil Fibonacci:")
                print(", ".join(hasil))

        elif pilih == "2":
            angka1 = int(input("Masukkan angka pertama: "))
            angka2 = int(input("Masukkan angka kedua: "))

            total = angka1 * angka2
            print(f"Hasilnya: {angka1} x {angka2} = {total}")

        elif pilih == "0":
            print("Program dihentikan.")
            break

        else:
            print("Input nggak sesuai, ulang lagi.")

menu()