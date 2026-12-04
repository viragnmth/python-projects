"""Skriv ett program som skriver ut de tio första talen i sjuans gångertabell."""
for n in range(1, 11):
    print("7*", n, "=", 7 *n)

#Låt användaren välja vilken gångertabell som ska skrivas ut.
    tal = int(input("Välj en gångertabell: "))
for n in range(1, 11):
    print(tal, "*", n, "=", tal * n)