print("S e r v e r  R e s t a r t  C o u n t d o w n")

svr_name = input("Bitte gib den Servernamen ein: ")
i = int(input("Bitte gib die Countdowndauer ein: "))

print("Servername: ", svr_name)
print("Countdown in Sekunden: ", i)

while i > 0:
    print(i)
    i = i - 1

print("Server ", svr_name, "wird neu gestartet")