# Lesson 07 - Limited while loops

passwort = input("Bitte Passwort eingeben: ")
versuche = 1

while passwort != "Python123" and versuche < 3:
    print("Falsches Passwort")
    passwort = input("Bitte ernneut eingeben: ")
    versuche += 1

if passwort == "Python123":
    print("Zugang gewährt")

else:
    print("Konto gesperrt")

    