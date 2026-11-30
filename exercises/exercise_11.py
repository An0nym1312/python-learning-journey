print("S e r v e r  L o g i n  S y s t e m")

svrname = input("Bitte gib den Servernamen ein: ")
user = input("Bitte gib den Nutzernamen ein: ")
passwd_ein = input("Bitte Passwort eingeben: ")
passwd = "Python123" 
fehlversuche = 0

while passwd_ein != passwd:
    print("Falsches Passwort.")
    fehlversuche += 1
    passwd_ein = input("Bitte Passwort erneut eingeben: ")

print("Zugang gewährt")
print("Fehlgeschlagene Anmeldungen: ", fehlversuche)
print("Login überprüfung abgeschlossen")
