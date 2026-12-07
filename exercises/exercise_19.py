zahl = 0
zaehler = 0
skip = 0

while zahl < 15:
    zahl += 4

    if zahl == 8:
        skip += 1
        continue

    zaehler += 1

    if zahl >= 15:
        break

    print(zahl)

print("Endwert:", zahl)
print("Gezählt:", zaehler)
print("Übersprungen:", skip)

# Durchlauf	    zahl vorher	    zahl danach	    zaehler	    skip	Ausgabe
# 1	                0	            4	            1	      0	        4
# 2	                4	            8	            1	      1	        –
# 3	                8	            12	            2	      1	        12
# 4	                12	            16	            3	      1	        –