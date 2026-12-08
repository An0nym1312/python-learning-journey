# Lesson 11 - Counters and Execution Order

zaehler = 0
skip = 0

for i in range(1, 8):
    zaehler += 1

    if i == 2:
        skip += 1
        continue

    if i == 5:
        break

    print(i)

print("Gezählt:", zaehler)
print("Übersprungen:", skip)

# Ein Zähler zählt nicht automatisch Schleifendurchläufe,
# sondern die Ausführungen seiner Erhöhungsanweisung.
# Die Position von break und continue entscheidet,
# welche nachfolgenden Anweisungen noch ausgeführt werden.