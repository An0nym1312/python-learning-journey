# - - - initializing the farmations
BOLD = "\033[1m"

# - - - initialize FG-Colors
CYAN = "\033[96m"
WHITE = "\033[97m"
GREEN = "\033[92m"
YELLOW = "\033[93m"

# - - - initialize BG-Colors
RED_BG = "\033[101m"

# - - - initialize RESET
RESET = "\033[0m"

print(CYAN + BOLD + "============================================================")
print("C Y B E R S E C U R I T Y  T E R M I N A L  D A S H B O R D")
print("============================================================" + RESET)

# - - - user input servername and cpu usage
user_servername = input("Servername: ")
cpu_usage = int(input("CPU-Auslastung: "))

# - - - output of given data
print("Server: ", user_servername)
print("CPU: ", cpu_usage, "%")

# - - - evaluation of the users input
if cpu_usage < 75:
    print(GREEN + BOLD + "[SUCCESS]" + RESET)

elif cpu_usage < 90:
    print(YELLOW + BOLD + "[WARNING]" + RESET)

else:
    print(RED_BG + WHITE + BOLD + "[CRITICAL] cpu usage critical" + RESET)

print("Dashbord scan complete")