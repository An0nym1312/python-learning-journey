# - - - additional libraries
import time

# - - - initialize formats
BOLD = "\033[1m"
ITALIC = "\033[3m"

# - - - initialize BG-colors
RED_BG = "\033[101m"
GREEN_BG = "\033[102m"

# - - - initialize FG-colors
BRIGHT_BLACK = "\033[90m"
CYAN = "\033[96m"
BLUE = "\033[94m"

# - - - initialize RESET
RESET = "\033[0m"

# - - - initialize status colors
SUCCESS = BOLD + GREEN_BG + BRIGHT_BLACK
ERROR = BOLD + RED_BG + BRIGHT_BLACK

print(BOLD + CYAN + "= = = = = = = = = = = = = = = = = = = = = =")
print("N E T W O R K  A S S E T  M A N A G E M E N T")
print("= = = = = = = = = = = = = = = = = = = = = =" + RESET)

# - - - create the origin list
network_devices = ['Router01', 'Switch01', 'Firewall01', 'AP01', 'Switch02']

# - - - output of len and content of origin list
print(network_devices)
print(len(network_devices))

# - - - changing the existing list
network_devices[1] = "Switch03"
network_devices.remove("AP01")

# - - - user interaction
user_input01 = input("Put in device name: ")

# - - - validate first device
while user_input01 == "":
    print(ERROR + "[DETECTED EMPTY STRING]" + RESET)
    time.sleep(5)
    print(BLUE + "Please Try Again" + RESET)
    user_input01 = input("Put in device name: ")

# - - - append first device
print(BLUE + "Adding device [PLEASE WAIT]. . .")
time.sleep(1)
network_devices.append(user_input01)
print("Device added" + RESET)
user_input02 = input("Put in device name: ")

# - - - validate second device
while user_input02 == "":
    print(ERROR + "[DETECTED EMPTY STRING]" + RESET)
    time.sleep(5)
    print(BLUE + "Please Try Again" + RESET)
    user_input02 = input("Put in device name: ")

# - - - append second device
print(BLUE + "Adding device [PLEASE WAIT]. . .")
time.sleep(1)
network_devices.append(user_input02)
print("Device added" + RESET)

# - - - output of modified list
print(network_devices)
print(len(network_devices))

print(network_devices[0])
print(network_devices[-1])

# - - - user index input
user_index = int(input("Put in positive Index: "))

# - - - validation of user index
while user_index < 0 or user_index >= len(network_devices):
    print(ERROR + "[UNSUPPORTED INDEX DETECTED]" + RESET)
    time.sleep(2)
    user_index = int(input("Put in positive index: "))

print(SUCCESS + "Chosen Device: ", network_devices[user_index] + RESET)

print(ITALIC + "Network Assest Management finished..." + RESET)
time.sleep(5)
print(BLUE + BOLD + "[TERMINAL CLOSED]" + RESET)