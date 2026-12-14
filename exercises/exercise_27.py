print("\033[1mS E R V E R  I N V E N T O R Y\033[0m")
print()

# - - - Initialize the List
servers = ['Web01', 'DB01', 'BackUp01', 'Mail01', 'Proxy01']

# - - - Output of all Servers
print("Serverinventar")
print(servers)
print()

# - - - Output Servers List Length
print("Anzahl der Server: ", len(servers))
print()

# - - - Output the name by its Index
print("Erster Server: ", servers[0])
print("Dritter Server: ", servers[2])
print("Letzter Server: ", servers[-1])
print("Vorletzter Server: ", servers[-2])
print()

# - - - Asking the User for an Index
user_index = int(input("Index eingeben: "))

# - - - Validation of user input
if user_index >= 0 and user_index < len(servers):
    print("\033[92mAusgewählter Server: ", servers[user_index], "\033[0m")

else: 
    print("\033[91mFehler bei der Ausgabe oder negativer Index eingegeben!\033[0m")

print()
print("Server Inventory abgeschlossen")