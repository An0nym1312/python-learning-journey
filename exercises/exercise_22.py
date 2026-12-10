print("\033[1mB A C K U P I N T E G R I T Y\033[0m")
anzahl = int(input("Anzahl Backups: "))

suc = 0
skip = 0
error = 0
proof = 0
i = 0

while anzahl > 0:
    print("Backup ", i + 1)
    status = input("Status: ")
    i = i + 1
    anzahl = anzahl - 1

    if status == "Gültig":
        suc = suc + 1
        proof = proof + 1
        print("\033[92mBackup fehlerfrei\033[0m")

    elif status == "Überspringen":
        skip = skip + 1
        print("\033[93mBackup wird übersprungen\033[0m")
        continue

    elif status == "Beschädigt":
        error = error + 1
        proof = proof + 1
        print("\033[91mIntegritätsfehler - Überprüfung abgebrochen\033[0m")    
        break

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Abgefragte Backups ", i)
print("Überprüfte Backups ", proof)
print("\033[92mGültige Backups ", suc, "\033[0m")
print("\033[93mÜbersprungene Backups ", skip, "\033[0m")
print("\033[91mBeschädigte Backups ", error, "\033[0m")
print("- - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("Backup-Überprüfung abgeschlossen")