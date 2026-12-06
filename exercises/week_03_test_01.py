print("\033[1mS E R V E R A U T H E N T I C A T I O N\033[0m")
servername = input("Servername: ")

print()

user = "Admin"
password = "Python123"
versuche = 0
false = 0
correct = False

while versuche < 3:

    user_ein = input("Bernutzername: ")
    password_ein = input("Passwort: ")

    if not (password_ein == password and user_ein == user):
        print("\033[91mAnmeldung fehlgeschlagen!\033[0m")
        versuche += 1
        false += 1

    else:
        correct = True
        versuche += 1
        break
    
print("Anmeldeversuche: " ,versuche)

if false == 3:
    print("\033[91mKonto Gesperrt\033[0m")

elif correct == True:
    print("\033[92mZugang gewährt!\033[0m")  

print("Anmeldeprüfung abgeschlossen.")