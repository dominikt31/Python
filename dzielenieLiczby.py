x = int(input("Podaj liczbę: "))
n = 0

# n = ceil(log10(x+1)) v
i = x
while i != 0:
    i //= 10
    n += 1

i = 0
divisor = 10

while i != n-1:
    a = x // divisor
    b = x % divisor
    i += 1
    divisor *= 10
    print(a, b)