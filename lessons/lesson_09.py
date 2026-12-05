# Lesson 09 - Break and Continue

for i in range(6, 1):
    print("server", i)

    if i == 3:
        print("Fehler erkannt!")
        break

print("Überwachung abgeschlossen")

# Continue

for i in range(1, 6):
    
    if i == 3:
        continue

    print("Server", i)

print("Überwachung beendet")


