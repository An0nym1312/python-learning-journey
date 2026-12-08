print("\033[1mN E T W O R K S E C U R I T Y\033[0m")

anzahl = int(input("Anzahl Geräte: "))
asked = 0
safe = 0
offline = 0
error = 0
proof = 0

while anzahl < 1: #Eingabevalidierung
    print("Keine Null oder negative Zahlen nutzen")
    anzahl = int(input("Anzahl Geräte: "))

for i in range(anzahl): 
    asked += 1
    print("Gerät: ", asked)
    status = input("Status: ")

    if status == "Sicher": # sichere Geräte
        print("\033[92mKeine Bedrohung erkannt\033[0m")
        safe += 1
        proof += 1

    elif status == "Offline": # offline Geräte
        print("\033[93mGerät wird übersprungen\033[0m")
        offline += 1
        continue

    elif status == "Bedrohung": #bedrohte Geräte
        print("\033[91mBedrohung erkannt - Scan abgebrochen\033[0m")
        error += 1
        proof += 1
        break

print("- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -")
# Zusammenfassung
print()
print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Abgefragte Geräte: ", asked)
print("Überprüfte Geräte: ", proof)
print("\033[92mSichere Geräte: ", safe, "\033[0m")
print("\033[93mOffline Geräte: ", offline, "\033[0m")
print("\033[91mGefährliche Geräte: ", error, "\033[0m")
print()
print("Sicherheitsscan abgeschlossen")