print("S E R V E R  I N V E N T O R Y  M A N A G E M E N T")

# - - - creating the inventory list
inventory_server = ['Web01', 'DB01', 'Backup01', 'Mail01'] # changed name to PEP8 conform one

# - - - output of the origin list
print(inventory_server)
print(len(inventory_server))

# - - - modifying the List
inventory_server[1] = "DB02"
inventory_server.remove("Mail01")
inventory_server.append("Proxy01")
inventory_server.append("GameServer01")

# - - - user server query
user_server = input("Servername zum hinzufügen eingeben: ")

# - - - validate user input
if user_server == "":
    print("leerer String erkannt, Eingabe abgebrochen")

else:
    inventory_server.append(user_server)

# - - - print modify list
print(inventory_server)
print(len(inventory_server))

# - - - using index (positive and negative)
print(inventory_server[0])
print(inventory_server[-1])

print("Server Inventory abgeschlossen")