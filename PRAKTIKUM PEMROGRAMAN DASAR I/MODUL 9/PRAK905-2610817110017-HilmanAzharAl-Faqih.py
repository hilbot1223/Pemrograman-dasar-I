n = int(input())
stok = {}

for i in range(n):
    data = input().split()
    nama = data[0]
    jumlah = int(data[1])

    stok[nama] = jumlah

m = int(input())

for i in range(m):
    data = input().split()
    nama = data[0]
    jumlah = int(data[1])

    if nama not in stok:
        print("Barang", nama, "tidak ada")
    elif stok[nama] < jumlah:
        print("Stok", nama, "tidak cukup")
    else:
        stok[nama] -= jumlah
        print("Terjual", nama, jumlah, "sisa", stok[nama])

print("Stok akhir :", stok)