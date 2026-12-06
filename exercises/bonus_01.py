print("\033[1mD A T A C E N T E R")
print("B A C K U P  M O N I T O R\033[0m")

anzahl = int(input("Anzahl Server: "))
skip = 0
error = 0
success = 0
ges = 0

for i in range(anzahl):
    print("Server ", i + 1)
    status = input("Backup-Status: ")
    ges += 1

    if status == "Wartung":
        print("\033[93mServer wird übersprungen\033[0m")
        skip += 1
        continue

    elif status == "Fehler":
        print("\033[91mBackup fehlgeschlagen")
        print("Überprüfung wird abgebrochen\033[0m")
        error += 1
        break

    elif status == "Erfolgreich": 
        print("\033[92mBackup erfolgreich\033[0m")
        success += 1

    else:
        print("\033[94mUngültige Eingabe\033[0m")
        status = input("Backup-Status: ")

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Abgefragte Server: ", ges)
print("Erfolgreiche Backups: ", success)
print("Übersprungene Server: ", skip)
print("Fehlgeschlagene Backups: ", error)
print()
print("Backup-Überprüfung abgeschlossen")