print("\033[1mD A T A  C E N T E R  A U D I T\033[0m")

# - - - Initialize and Declare variables
safe_server = 0 
skipped_server = 0
error_server = 0
reachable_server = 0
audit_success = True

server_count = int(input("Serveranzahl: "))

for i in range(server_count):
    print("Server ", i + 1)
    server_status = input("Serverstatus: ")
    
    # - - - Status safe
    if server_status == "Sicher":
        safe_server = safe_server + 1 
        reachable_server = reachable_server + 1
        print("\033[92mServer ist Sicher\033[0m")

    # - - - Server has to be reachable to be checked
    elif server_status == "Wartung":
        skipped_server = skipped_server + 1
        print("\033[93mServer in Warung\033[0m")
        continue

    # - - - On error end the for loop
    elif server_status == "Kritisch":
        error_server = error_server + 1
        reachable_server = reachable_server + 1
        audit_success = False
        print("\033[91mKritsche Sicherheitswarnung\033[0m")
        break

# - - - Summerize the Data
print("ZUSAMMENFASSUNG\033[0m")
print("Abgefragte Server: ", i + 1)
print("Überprüfte Server: ", reachable_server, "\033[0m")
print("\033[92mErfolgreiche Server: ", safe_server, "\033[0m")
print("\033[93mÜbersprungene Server: ", skipped_server, "\033[0m")
print("\033[91mBedrohte Server: ", error_server, "\033[0m")
print("Audit-Status: ")

# - - - Analysis of Audit status
if not audit_success:
    print("\033[1m\033[91mSicherheitsaudit abgebrochen\033[0m")

else:
    print("\033[1m\033[92mSicherheitsaudit abgeschlossen\033[0m")

print("Datacenter Security Audit beendet")