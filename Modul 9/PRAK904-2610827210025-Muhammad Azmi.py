n = int(input())
stok = {}

for _ in range(n):
    barang, jumlah = input().split()
    stok[barang] = int(jumlah)

dicari = input()

for barang, jumlah in stok.items():
    print(f"{barang}: {jumlah}")

if dicari in stok:
    print(f"Stok {dicari} saat ini: {stok[dicari]}")
else:
    print(f"Barang {dicari} tidak ada di gudang")