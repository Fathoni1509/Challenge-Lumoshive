# Fathoni Nur Habibi - Challenge Lumoshive

# bikin array untuk simpan string per bagian
bagian_a = []
bagian_b = []
bagian_c = []
operator = []

# terima input user format string
persamaan = input("Input persamaan (a + b = c): ")

# posisi pengisian ke array saat ini 
current = bagian_a

plus_banyak = 0 # hitung banyak tanda +
equal_banyak = 0 # hitung banyak tanda =

# looping cek satu persatu input string user
for i in persamaan:
    if i == '+':
        plus_banyak += 1
        if plus_banyak > 1:    # lebih dari satu +
            print("Input tidak sesuai format")
            exit()
        operator.append('+')
        current = bagian_b

    elif i == '=':
        equal_banyak += 1
        if equal_banyak > 1:   # lebih dari satu =
            print("Input tidak sesuai format")
            exit()
        operator.append('=')
        current = bagian_c

    elif i.isdigit():
        current.append(i)

    elif i == ' ':
        continue

    else:
        print("Input tidak sesuai format")
        exit()

# Cek format operator, harus 1 + dan 1 =
if plus_banyak == 0 or equal_banyak == 0:
    print("Input tidak sesuai format")
    exit()

# gabungkan tiap elemen di array jadi satu
str_a = ""
for x in bagian_a:
    str_a += x

str_b = ""
for x in bagian_b:
    str_b += x

str_c = ""
for x in bagian_c:
    str_c += x

# periksa apakah ada bagian yg belum diisi
if str_a == "" or str_b == "" or str_c == "":
    print("Input tidak sesuai format")
    exit()

# ubah string hasil penggabungan jadi integer
int_a = int(str_a)
int_b = int(str_b)
int_c = int(str_c)

# balik string jika ada yg keliru
balik_a = ""
for i in range(len(str_a)-1, -1, -1):
    balik_a += str_a[i]

balik_b = ""
for i in range(len(str_b)-1, -1, -1):
    balik_b += str_b[i]

balik_c = ""
for i in range(len(str_c)-1, -1, -1):
    balik_c += str_c[i]

# Konversi balik ke integer
int_balik_a = int(balik_a)
int_balik_b = int(balik_b)
int_balik_c = int(balik_c)

# pengecekan hasil
if int_a + int_b == int_c:
    print(f"Cek: {int_a} + {int_b} = {int_c}")
    print("Ouput: correct")
elif int_balik_a + int_b == int_c:
    print(f"Cek: {int_balik_a} + {int_b} = {int_c} bukan ({int_a})")
    print(f"{str_a} terbalik = {int_balik_a}")
    print("Ouput: a,", balik_a)
elif int_a + int_balik_b == int_c:
    print(f"Cek: {int_a} + {int_balik_b} = {int_c} bukan ({int_b})")
    print(f"{str_b} terbalik = {int_balik_b}")
    print("Ouput: b,", balik_b)
elif int_a + int_b == int_balik_c:
    print(f"Cek: {int_a} + {int_b} = {int_balik_c} bukan ({int_c})")
    print(f"{str_c} terbalik = {int_balik_c}")
    print("Ouput: c,", balik_c)
else:
    print("no solution")
