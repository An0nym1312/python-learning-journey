print("\033[1mN E T Z W E R K M O N I T O R\033[0m")
anzahl = int(input("Anzahl Netzwerkpakete: "))

success = 0
skip = 0
error = 0

for i in range(anzahl):

    print("Paket ", i + 1)
    status = input("Status: ")

    if status == "OK":
        print("\033[92mPaket erfolgreich überprüft\033[0m")
        success += 1

    elif status == "Ignorieren":
        print("\033[93mPaket wird übersprungen\033[0m")
        skip += 1
        continue

    elif status == "Gefahr":
        print("\033[91mBedrohung erkannt")
        print("Überprüfung wird abgebrochen\033[0m")
        error += 1
        break

print("\033[1mZ U S A M M E N F A S S U N G\033[0m")
print("Erfolgreiche Pakete: ", success)
print("Ignorierte Pakete: ", skip)
print("Gefährliche Pakete: ", error)
print()
print("Paketüberprüfung abgeschlossen")