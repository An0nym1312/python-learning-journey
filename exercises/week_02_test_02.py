print("Datacenter Security System")

user = input("Bitte geben sie ihren Username ein: ")
passwd_ein = input("Bitte Passwort eingeben: ")
status = input("Bitte geben sie den Status ihres Kontos ein (Aktiv o. Gesperrt): ")
work = input("Welche Tätigkeit wollen sie durchführen? (Wartung o. Monitoring): ")
passwd = "Python123"

if not (status == "Gesperrt"):

    if passwd == passwd_ein and (user == "Admin" or user == "Techniker"):
        print("Anmeldung erfolgreich... Berechtigung werden geprüft")

        if user == "Admin" and (work == "Wartung" or work == "Monitoring"):
            print("Erlaubt Admin Zugang genehmigt")

        elif user == "Techniker" and work == "Monitoring":
            print("Erlaubt Techniker Monitoring genehmigt")

        else:
            print("Zugang nicht erlaubt. Fehlende Berechtigung")

    else:
        print("Zugang nicht erlaubt. Falsches Passwort o. Benutername")

else:
    print("Konto gesperrt.")

print("Datacenter Zugangskontrolle abgeschlossen")