az = float(input("Masukkan angka/bilangan:"))
bz = float(input("Masukkan angka/bilangan:"))
cz =  float(input("Masukkan angka/bilangan:"))
if az >= bz and az >= cz:
    angka_terbesar = az
elif bz >= az and bz >= cz:
    angka_terbesar = bz
else:
    angka_terbesar = cz
print("Angka terbesar adalah", angka_terbesar)