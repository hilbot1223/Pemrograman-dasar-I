belanja = input().split(", ")
tambah = input()
beli = input()

belanja.append(tambah)

if beli in belanja:
    belanja.remove(beli)
else:
    print(beli, "tidak ada di daftar")

print("Daftar belanja :", belanja)
print("Jumlah barang :", len(belanja))