print("Server PIN Control")

svr_name = input("Bitte Servername eingeben: ")
pin_ein = int(input("Bitte gib die 4 stellige PIN ein: "))
pin = 4711
versuche = 1

while pin_ein != pin and versuche < 3:
    print("Falsche Pin")
    pin_ein = int(input("Bitte 4 stellige PIN erneut eingeben: "))
    versuche += 1

if pin == pin_ein:
    print("Zugang gewährt")

else:
    print("Zu viele Versuche bitte versuche es später erneut")

print("Liebe Grüße ihr Admin Team")