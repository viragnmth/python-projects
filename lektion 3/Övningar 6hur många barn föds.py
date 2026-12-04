#Tänk dig att ett barn föds var 7:e sekund. Hur många barn föds på 5 år? 
dagar = 365
timmar = 24
minuter = 60
sekunder = 60
# sekunder på ett dygn
sekunder_dygn = timmar * minuter * sekunder
# sekunder på ett år
sekunder_ar = sekunder_dygn * dagar
# sekunder på fem år
fem_ar = sekunder_ar * 5
print("Antal sekunder på fem år:", fem_ar)
barn = fem_ar // 7
print( barn ,"varje 7 sec")