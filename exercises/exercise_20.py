print("\033[1mS E R V E R D I A G N O S T I C\033[0m")

anzahl = int(input("Anzahl Server: "))
asked = 0
success = 0
skip = 0
error = 0

while anzahl < 1: #oder wo hätte ich die whileschleife nutzen sollen
    print("Keine Null oder negative Zahlen nutzen")
    anzahl = int(input("Anzahl Server: "))

while anzahl > 0:
    asked += 1
    print("Server ", asked)
    anzahl -= 1
    status = input("Status: ")

    if status == "OK":
        print("\033[92mDiagnose erfolgreich\033[0m")
        success += 1

    elif status == "Wartung":
        print("\033[93mServer wird übersprungen\033[0m")
        skip += 1
        continue

    elif status == "Fehler":
        print("\033[91mFehler erkannt - Diagnose abgebrochen\033[0m")
        error += 1
        break

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
print()
print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Abgefragte Server: ", asked)
print("\033[92mErfolgreiche Server: ", success, "\033[0m")
print("\033[93mÜbersprungene Server: ", skip, "\033[0m")
print("\033[91mFehlerhafte Server: ", error, "\033[0m")
print()
print("Serverdiagnose abgeschlossen")