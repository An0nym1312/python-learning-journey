# First Refactoring

print("\033[1mS E R V E R  C O N N E C T I O N - C H E C K\033[0m")

server_count = int(input("Anzahl Server: "))
# - - - Initialize variables
failed_count = 0
is_success = True

# - - - Checking the servers
for i in range(server_count):
    print("Server ", i + 1)
    server_status = input("Status: ")

    if server_status == "Online":
        print("\033[92mServer erreichbar\033[0m")

    # - - - Stop the entire check because every server
    #       must be reachable for a successful result.
    elif server_status == "Offline":
        failed_count = failed_count + 1
        is_success = False
        print("\033[91mServer nicht erreichbar\033[0m")
        break

# - - - Summarize the results
print("Abgefragte Server: ", i + 1)
print("Erreichbare Server: ", (i + 1) - failed_count)

# - - - Evaluate the overall check result
if not is_success:
    print("\033[1m\033[91mÜberprüfung fehlgeschlagen\033[0m")

else:
    print("\033[1m\033[92mÜberprüfung erfolgreich\033[0m")

# - - - Print the completion message
print("Überprüfung abgeschlossen")