import time
from datetime import datetime
import random

print("Uppgift 1\n")
nu = datetime.now()
print("Datum och tid:", nu)


print("\nUppgift 2\n")
print("Bara datum:", nu.date())
print("Bara tid:", nu.time())


print("\nUppgift 6\n")
print("Full månad:", nu.strftime("%d %B %Y"))


print("\nUppgift 7\n")
print("Kort månad:", nu.strftime("%d %b %Y"))


print("\nUppgift 8\n")
månader = [
    "Januari", "Februari", "Mars", "April", "Maj", "Juni",
    "Juli", "Augusti", "September", "Oktober", "November", "December"
]

månad = månader[nu.month - 1]
print("Svenskt datum:", nu.day, månad, nu.year)


print("\nUppgift 3\n")
print("Klocka (tryck CTRL+C för att stoppa):")
try:
    while True:
        nu = datetime.now()
        print(nu.strftime("%H:%M:%S"), end="\r")
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStoppad klocka")


print("\nUppgift 4\n")
input("Tryck ENTER för att starta tidtagning")
start = time.time()

input("Tryck ENTER för att stoppa")
slut = time.time()

tid = slut - start
print("Tid:", round(tid, 2), "sekunder")


print("\nUppgift 5\n")
print("Gissa en siffra mellan 1 och 5")

tal = random.randint(1, 5)
gissning = int(input("Din gissning: "))

nu = datetime.now()
print("Tid:", nu.strftime("%H:%M:%S"))

if gissning == tal:
    print("Rätt!")
else:
    print("Fel! Rätt svar var", tal)


print("\nUppgift 9\n")
år = int(input("Ange år: "))
månad = int(input("Ange månad (1-12): "))
dag = int(input("Ange dag: "))

användar_datum = datetime(år, månad, dag)
idag = datetime.now()

skillnad = idag - användar_datum
print("Antal dagar:", skillnad.days)


print("\nUppgift 10\n")
sekunder = int(input("Hur många sekunder ska timern vara? "))

while sekunder > 0:
    print("Tid kvar:", sekunder, "sek")
    time.sleep(1)
    sekunder -= 1

print("Tiden är ute!")