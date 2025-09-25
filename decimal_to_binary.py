def decToBin(n):
    bin = []
    while n>0 :
        bit = n%2
        bin.append(str(bit))
        n//=2

    bin.reverse()
    return "".join(bin)

print(decToBin(10))
