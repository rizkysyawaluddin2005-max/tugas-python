nim = input("Masukkan NIM: ")

x = int(nim[-1])
y = int(nim[-2])

z = x + y
z = z + z

#nilai z ditambah z karena kalimat "z diubah menjadi 1x lebih besar dari nilainya saat ini." membingukan karena kalo lebih besar 1x berarti nilainya tetap.

x = y
y = 7

print("Nilai x =", x)
print("Nilai y =", y)
print("Nilai z =", z)

