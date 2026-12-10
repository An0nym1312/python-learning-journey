print("\033[1mD A T A C E N T E R  S E C U R I T Y  A U D I T\033[0m")
anzahl = int(input("Anzahl Server: "))

suc = 0
skip = 0
error = 0
i = 0
audit = True

for i in range (anzahl):
    print("Server ", i + 1)
    status = input("Status: ")

    if status == "Sicher":
        suc = suc + 1
        print("\033[92mKeine Sicherheitslücke erkannt\033[0m")

    elif status == "Wartung":
        skip = skip + 1
        print("\033[93mServer wird übersprungen\033[0m")
        continue

    elif status == "Sicherheitslücke":
        error = error + 1
        audit = False
        print("\033[91mSicherheitslücke erkannt - Audit abgebrochen\033[0m")    
        break

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Abgefragte Server ", i + 1)
print("\033[92mSichere Server ", suc, "\033[0m")
print("\033[93mÜbersprungene Server ", skip, "\033[0m")
print("\033[91mUnsichere Server ", error, "\033[0m")
print("- - - - - - - - - - - - - - - - - - - - - - - - - - - -")

if not audit == True:
    print("\033[1m\033[91mA U D I T  F E H L G E S C H L A G E N\033[0m")
else: 
    print("\033[1m\033[92mA U D I T  E R F O L G R E I C H\033[0m")

print("Sicherheitsaudit abgeschlossen")