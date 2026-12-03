print("D A T A  C E N T E R  C P U  M O N I T O R")
serveranzahl = int(input("Anzahl der Server: "))
critical = 0

print()
for i in range(serveranzahl):
    print("--- Server", i+1, "---")
    srv_name = input("Servernamen: ")
    cpu = int(input("CPU Auslastung: "))
    
    if cpu < 75:
        print("\033[92mStatus: Normal\033[0m")

    elif cpu < 90:
        print("\033[93mStatus: Warnung\033[0m")

    else:
        print("\033[91mStatus: Kritisch\033[0m")
        critical = critical + 1
    print()

print("Zusammenfassung")
print("Überprüfte Server: ", serveranzahl)    
print("\033[91mKritische Server: ", critical, "\033[0m")
print("\033[1mServer Monitoring abgeschlossen.\033[0m")

