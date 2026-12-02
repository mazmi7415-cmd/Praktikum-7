n = int(input())
daftar_kota = []

for _ in range(n):
    data = input().split()
    kota = (data[0], float(data[1]), float(data[2]))
    daftar_kota.append(kota)

for nama, lintang, bujur in daftar_kota:
    print(f"{nama}: lintang {lintang}, bujur {bujur}")

print(f"Tujuan pertama: {daftar_kota[0]}")