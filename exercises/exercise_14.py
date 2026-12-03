print("S e r v e r  C o n n e c t i o n  M o n i t o r")

srv_name = input("Bitte geben sie den Servernamen ein: ")
connection = input("Bitte geben sie den Verbindungstatus ein (online o. offline): ")
versuche = 1

while connection != "online" and connection != "offline":
    print("Bitte nutzen sie nur online o. offline")
    connection = input("Bitte geben sie den Verbindungsstatus ein: ")

while connection != "online" and versuche < 5:
    print("Fehler beim Verbindungsaufbau. Bitte erneut versuchen")
    versuche += 1
    connection = input("Bitte geben sie den Verbindungsstatus erneut ein: ")

if connection == "online":
    print("Verbindungsaufbau erfolgreich")

else: 
    print("Verbindung fehlgeschlagen")
    print("Bitte Serverkonnektivität prüfen")

print("Verbindungsversuche: ", versuche)
print("Connection Monitoring abgeschlossen")