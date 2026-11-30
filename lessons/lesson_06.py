# Lesson 06 - While Loops

zahl = 1

while zahl <= 5:
    print(zahl)
    zahl = zahl + 1

print("Schleife abgeschlossen")

# Countdown

countdown = 5

while countdown > 0:
    print(countdown)
    countdown -= 1

print("System wird gestartet...")

# Interactive while Loop

passwort = input("Bitte Passwort eingeben: ")

while passwort != "Python123":
    print("Falsches Passswort")
    passwort = input("Bitte erneut eingeben")

print("Zugang gewährt")

