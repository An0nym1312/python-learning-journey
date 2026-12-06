print("\033[1mD A T A C E N T E R  S E C U R I T Y  C E N T E R\033[0m")

count = int(input("Anzahl der Server: "))
krit = 0
skipped = 0
überprüft = 0
print()

for i in range(count):
    print("- - - Server " ,i + 1, "- - -" )
    status = input("Betriebsstatus: ")

    if status == "offline":
        print("\033[93mServer offline - übersprungen\033[0m")
        skipped += 1
        continue

    cpu = int(input("CPU-Auslastung: "))
    überprüft +=1

    if status == "online" and cpu < 75:
        print("\033[92mStatus: Normal\033[0m")

    elif status == "online" and cpu < 95:
        print("\033[93mStatus: Warnung\033[0m")

    else:
        print("\033[91mStatus: Kritisch!")
        print("Überwachung abgebrochen\033[0m")
        krit += 1
        break

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("\033[1mZusammenfassung\033[0m")
print("Überwachte Server: ", überprüft)
print("Übersprungene Server: ", skipped)
print("Kritische Server: ", krit)
print()
print("Security Monitoring beendet.")