# Lesson 10 - Dry Run
# Schreibtischtest und Programmabläufe

zahl = 0
zaehler = 0

while zahl < 6:
    zahl += 2
    zaehler += 1
    print(zahl)

print("Durchläufe:", zaehler)
print("Endwert:", zahl)

# Schreibtischtest

# Durchlauf	    zahl vorher	    Bedingung zahl < 6	    zahl danach	    zaehler	    Ausgabe
# Start	            0	                –	                0	            0	        –
# 1	                0	                True	            2	            1	        2
# 2	                2	                True	            4	            2	        4
# 3	                4	                True	            6	            3	        6
# Ende	            6	                False	            6	            3	        –

# Eine while-Bedingung wird vor jedem Schleifendurchlauf geprüft.
# Änderungen an Variablen innerhalb der Schleife führen
# nicht automatisch zu einer erneuten Bedingungsprüfung.
# Ein Schreibtischtest hilft, Variablenwerte und
# Anweisungsreihenfolgen systematisch nachzuvollziehen.