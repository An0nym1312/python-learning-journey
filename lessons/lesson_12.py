# Lesson 12 - Boolean Flags and Program States

fehler_erkannt = False

for i in range(1, 6):
    print("Server", i)

    if i == 3:
        fehler_erkannt = True
        break

# Nach der Schleife wird der gespeicherte Zustand ausgewertet.
if fehler_erkannt:
    print("Überwachung fehlgeschlagen")
else:
    print("Überwachung erfolgreich")

print("Programm abgeschlossen")