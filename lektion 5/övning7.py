poang = int(input("Hur många poäng fick du? "))

if poang < 50:
    print("Ej godkänt")
elif poang < 60:
    print("Ditt betyg är: E")
elif poang < 70:
    print("Ditt betyg är: D")
elif poang < 80:
    print("Ditt betyg är: C")
elif poang < 90:
    print("Ditt betyg är: B")
else:
    print("Ditt betyg är: A")