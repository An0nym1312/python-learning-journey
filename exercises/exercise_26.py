print("\033[1mN E T W O R K  D E V I C E  H E A L T H  C H E C K\033[0m")

# - - - Declare and initialize the Variables
device_online = 0
device_maintenance = 0
device_failed = 0
device_reached = 0
scan_successfull = True
device_count = int(input("Geräteanzahl: "))

# - - - For loop for status input
for i in range(device_count):
    print("Server ", i + 1)
    device_status = input("Status eingeben: ")

# - - - Validierung des Statuses
    if device_status == "Online":
        device_online = device_online + 1
        device_reached = device_reached + 1
        print("\033[92mGerät in Ordnung\033[0m")

# - - - If Device is in Maintanance, no chance to check
    elif device_status == "Wartung":
        device_maintenance = device_maintenance + 1
        print("\033[93mGerät nicht erreichbar - Gerät übersprungen\033[0m")
        continue

# - - - Device Offline ends the loop forcefully
    elif device_status == "Offline":
        device_failed = device_failed + 1
        device_reached = device_reached + 1
        print("\033[91mGerät ist offline")
        print("Scan wird abgebrochen\033[0m")
        scan_successfull = False
        break

# - - - Checks if scan succesful is true or false
if not scan_successfull:
    print("\033[1m\033[91mFehler beim Scan, Bitte erneut versuchen oder SysAdmin kontaktieren\033[0m")

else:
    print("\033[1m\033[92mScan erfolgreich\033[0m")

# - - - Summarize the inputs in a status
print("\033[1mStatus:\033[0m")
print("\033[92mOnline Geräte: ", device_online, "\033[0m")
print("\033[96mErreichte Geräte: ", device_reached, "\033[0m")
print("\033[95mAbgefragte Geräte: ", i + 1, "\033[0m")
print("\033[93mÜbersprungene Geräte: ", device_maintenance, "\033[0m")
print("\033[91mFehlgeschlagene Geräte: ", device_failed, "\033[0m")
print()
print("Health Check beendet")