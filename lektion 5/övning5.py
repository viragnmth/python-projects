# Användaren svarar om patienten är ett barn
svar = input("Är patienten ett barn? Y/N: ")

# Om svaret är "Y" ska patienten ha 500 mg
if svar == "y":
    print("Patienten ska ha 500 mg per dag.")

# Annars ska patienten ha 750 mg
else:
    print("Patienten ska ha 750 mg per dag.")