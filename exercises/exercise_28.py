print("\033[1mN E T W O R K  D E V I C E  I N V E N T O R Y\033[0m")

# - - - Initialize the devices list
devices = ['Web01', 'DB01', 'BackUp01', 'Mail01', 'Proxy01', 'GameServer01']

# - - - print the list completly
print(devices)

# - - - print the length of the list using len()
print(len(devices))

# - - - print single items using the positiv and negative index
print(devices[1])
print(devices[-3])

# - - - getting the user input
user_input = int(input("Ganzahligen Index eingeben: "))

# - - - validating the user input
if not user_input < 0 and user_input < len(devices):
    print("\033[92m",devices[user_input], "\033[0m")

else:
    print("\033[91m", user_input, "Negativer oder zu großer Index\033[0m")

# - - - separte finishing message
print("Network Inventory erfolgreich abgeschlossen")