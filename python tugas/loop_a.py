baris = 4
kolom = 20

for i in range(baris):
    for j in range(kolom):
        if i == 0 or i == baris-1 or j == 0 or j == kolom-1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

n = 4

for i in range(1, n+1):
    print(" "*(n-i) + "*"*(2*i-1))

for i in range(n-1, 0, -1):
    print(" "*(n-i) + "*"*(2*i-1))