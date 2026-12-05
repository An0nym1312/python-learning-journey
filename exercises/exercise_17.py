print ("\033[1mS E R V E R  S I C H E R H E I T S  S C A N\033[0m")

for i in range(1, 11):
    if i == 4:
        print("\033[93mServer" ,i, ": Wartungsmodus - übersprungen\033[0m")
        continue

    if i == 8:
        print("\033[91mServer" ,i, ": Kritischer Sicherheitesfehler!\033[0m")
        break

    print("\033[92mServer" ,i, ": Überwachung erfolgreich\033[0m")

print("Securityscan beendet")