print("\033[1mS E R V E R  A U T H E N T I C A T I O N  S Y S T E M\033[0m")

# --- Declare and Initialize Variables
user_name = "Admin"
password_set = "Python123"
attempt_count = 0
successful_login = False
failed_tries = 0

# --- Users input
server_name = input("Servernamen eingeben: ")

# - - - User input Name and Passwd
while attempt_count < 3:
    input_name = input("Benutzername: ")
    input_password = input("Password: ")
    attempt_count = attempt_count + 1
    
    if input_name == user_name and password_set == input_password:
        successful_login = True
        print("\033[92mLogin successfull\033[0m")
        break

    else:
        failed_tries = failed_tries + 1
        print("\033[91mPassword or User false\033[0m")

# - - - Summarize the tries
print("\033[94mServer", server_name, "\033[0m")
print("Gesamtversuche: ", attempt_count)
print("\033[91mFehlversuche: ", failed_tries, "\033[0m")

# - - - Validating the Access
if not successful_login:
    print("\033[1m\033[91mKonto gesperrt\033[0m")

else:
    print("\033[1m\033[92mZugang gewährt\033[0m")