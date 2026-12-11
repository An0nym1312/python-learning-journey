# Das ist ein Kommentar

print("\033[1mS E R V E R  C O N N E C T I O N - C H E C K\033[0m")

anzahl = int(input("Anzahl Server: "))

err = 0
proof = True

for i in range(anzahl):
    print("Server ", i + 1)
    status = input("Status: ")

    if status == "Online":
        print("\033[92mServer erreichbar\033[0m")

    elif status == "Offline":
        err = err + 1
        proof = False
        print("\033[91mServer nicht erreichbar\033[0m")
        break

print("Abgefragte Server: ", i + 1)
print("Erreichbare Server: ", (i + 1) - err)
if not proof == True:
    print("\033[1m\033[91mÜberprüfung fehlgeschlagen\033[0m")

else:
    print("\033[1m\033[92mÜberprüfung erfolgreich\033[0m")

print("Überprüfung abgeschlossen")