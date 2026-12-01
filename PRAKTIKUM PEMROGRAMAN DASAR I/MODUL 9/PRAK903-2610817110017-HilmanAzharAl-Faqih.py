n = int(input())
kota = []

for i in range(n):
    data = input().split()
    nama = data[0]
    lintang = float(data[1])
    bujur = float(data[2])

    titik = (nama, lintang, bujur)
    kota.append(titik)

for nama, lintang, bujur in kota:
    print(nama + " : lintang " + str(lintang) + ", bujur " + str(bujur))

print("Tujuan pertama :", kota[0])