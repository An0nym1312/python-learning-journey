print("IT Hardware Budget Rechner")
print()

unternehmen = input("Bitte gib den Namen des Unternehmens ein: ")
budget = float(input("Bitte geben sie das zur verfügungstehende Budget ein (Gleitkommazahlen sind möglich): "))
comp = float(input("Bitte geben sie die Kosten eines PCs ein (Gleitkommazahlen sind möglich): "))
menge = int(input("Bitte geb die Anzahl der benötigten PCs ein: "))
kosten_pc = comp * menge
zube = float(input("Bitte gib die Gesamtkosten für den Zubehör ein (Gleitkommazahlen sind möglich): "))
kosten_ges = kosten_pc + zube
rest = budget - kosten_ges

print()
print("++++++++++++++++++++++++++++++++++++++++++++++++")
print("I T  H a r d w a r e  B u d g e t  R e c h n e r")
print("++++++++++++++++++++++++++++++++++++++++++++++++")

print("Unternehmen: ", unternehmen)
print()
print("Budget: ", budget, "€")
print()
print("Gesamte Kosten: ", kosten_ges, "€")
print()
print("Rest: ", rest, "€")
print()

if rest == 0:
    print("Budget vollkommen ausgeschöpft.")

elif rest < 0:
    print("W A R N U N G: Budget überschritten!")

elif rest > 0 and rest < 200:
    print("Anschaffung möglich - geringe Reserve")

else:
    print("Anschaffung möglich - ausreichende Reserve")

print("Budgetberechnung abgeschlossen")