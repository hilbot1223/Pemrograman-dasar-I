nilai = []

for x in input().split():
    nilai.append(int(x))

nilai.sort()

print("Nilai urut :", nilai)
print("Tertinggi :", max(nilai))
print("Terendah :", min(nilai))
print("Rata-rata : {:.2f}".format(sum(nilai) / len(nilai)))