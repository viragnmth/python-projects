def adderaHundra(lista):
    summa = 0
    for tal in lista:
        summa = summa + tal
    summa = summa + 100
    return summa

print(adderaHundra([100, 300, 400, 3]))

def adderaHundra(lista):
    summa = sum(lista)       # lägg ihop alla tal
    slutsumma = summa + 100  # lägg till 100
    return slutsumma

print(adderaHundra([100, 300, 400, 3]))