#fråga - efter ålder
#om 15 plus
#skriv ut får köra
#annars:
#skriv ut du får inte köra moped
while True:
    alder = int(input("Hur gammal är du? "))

    if alder > 16:
        print("Du får köra moped")
    else:
        print("Du får inte köra moped")

        break