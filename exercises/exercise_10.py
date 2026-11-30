print("S e r v e r  B a c k u p  C o n t r o l")
svrname = input("Bitte geb den Servernamen ein: ")
user = input("Bitte gib deinen Benutzernamen ein: ")
status = input("Bitte geb den Serverstatus ein (online o. offline): ")
frei = float(input("Bitte geb den verfügbaren Speicherplatz in GB ein (Gleitkommazahlen sind möglich): "))

if not (status == "online"):
    print("Server ist offline")

elif user == "Admin" or user == "Techniker":
    print("Anmeldung erfolgreich. Verfügbarer Speicherplatz wird geprüft")

    if frei >= 100:
        print("Backup erlaubt")

    else:
        print("Speicherplatz zu gering")

else:
    print("Keine Berechtigung für diese Aktion")

print("Backup Protocol ausgeführt")