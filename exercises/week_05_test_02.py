# - - - initialize formats
BOLD = "\033[1m"
ITALIC = "\033[3m"
UNDERLINE = "\033[4m"

# - - - initialize BG-colors
RED_BG = "\033[101m"
GREEN_BG = "\033[102m"
YELLOW_BG = "\033[103m"

# - - - initialize FG-colors
CYAN = "\033[96m"
BLUE = "\033[94m"

# - - - initialize RESET
RESET = "\033[0m"

# - - - initialize status colors
SUCCESS = BOLD + GREEN_BG
ERROR = BOLD + RED_BG
WARNING = ITALIC + YELLOW_BG
TERMINAL_INFO = BLUE + ITALIC

# - - - initialize counters
success_server = 0
maintenance_server = 0
error_server = 0
checked_server = 0
scan_success = True

print(CYAN + BOLD + "= = = = = = = = = = = = = = = = = = = = = = = = = =")
print("D A T A C E N T E R  S E C U R I T Y  M O N I T O R")
print("= = = = = = = = = = = = = = = = = = = = = = = = = =" + RESET)

# - - - creating an empty list
server_list = []

server_count = int(input("Wie viele Server wollen sie überprüfen: "))

# - - - ask for the name and status
for i in range(server_count):
    server_name = input("Servername: ")
    server_status = input("Status: ")
    server_list.append(server_name)
    checked_server += 1

    # - - - online server
    if server_status == "Online":
        print(SUCCESS + "[SUCCESS]" + RESET)
        success_server += 1

    # - - - maintenance cant get checked
    elif server_status == "Wartung":
        print(WARNING + "[MAINTENANCE]" + RESET)
        maintenance_server += 1
        continue

    # - - - critical error intrerupt the for loop
    elif server_status == "Kritisch":
        print(ERROR + "[CRITICAL - SCAN ABORTED]" + RESET)
        error_server += 1
        scan_success = False
        break

# - - - Summary
print(CYAN + "Z U S A M M E N F A S S U N G" + RESET)
print(TERMINAL_INFO)
print(server_list)
print("[", len(server_list), "]" + RESET)
print(BLUE + "Abgefragte Server: ", checked_server, "" + RESET)
print(SUCCESS + "Erfogreiche Überprüfung: ", success_server, "" + RESET)
print(WARNING + "Wartung: ", maintenance_server, "" + RESET)
print(ERROR + "Kritisch: ", error_server, "" + RESET)

if not scan_success:
    print(ERROR + UNDERLINE + "[V A L I D A T I O N  F A I L E D]" + RESET)

else:
    print(SUCCESS + UNDERLINE + "[V A L I D A T I O N  S U C C E S S]" + RESET)

print(TERMINAL_INFO + "[CLOSING TERMINAL]" + RESET)