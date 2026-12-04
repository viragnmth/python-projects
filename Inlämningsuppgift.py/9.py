#Program 9 
#Skriv ett program som frågar efter priset på en vara (decimaltal) och hur många man köper (heltal).
#Programmet ska visa totalpriset avrundat till två decimaler.
#Exempel: priset 24.95 och antal 3 ger: Totalpris: 74.85 kr.
pris= float(input("Skriv priset på varan:"))
antal=int(input("Hur många vill du köpa?"))
Totalpris=pris*antal
print("Totalpris:", round(Totalpris,2), "kr")