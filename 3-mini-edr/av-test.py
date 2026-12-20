import platform
import hashlib
import time
from pathlib import Path

# Kontrollera operativsystem
system = platform.system()
print(f"[*] Operativsystem: {system}")

if system == "Darwin":
    print("[+] macOS upptäckt. Mac-anpassad testversion startar.")
elif system == "Windows":
    print("[+] Windows upptäckt.")
elif system == "Linux":
    print("[+] Linux upptäckt.")
else:
    print("[!] Okänt operativsystem. Avbryter.")
    exit()

# EICAR-teststräng
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256: {sha256_hash}")
print(f"[*] VirusTotal: https://www.virustotal.com/gui/file/{sha256_hash}")

# Skapa testfil i projektmappen
filnamn = Path("AV-TEST-NOT-DANGEROUS.txt")

try:
    filnamn.write_text(eicar_str, encoding="utf-8")
    print(f"[+] Testfil skapad: {filnamn}")

    time.sleep(3)

    if filnamn.exists():
        innehall = filnamn.read_text(encoding="utf-8")

        if innehall == eicar_str:
            print("[!] Testfilen finns kvar och kan läsas.")
            print("[!] Ingen AV-reaktion kunde bekräftas.")
        else:
            print("[!] Filens innehåll har förändrats.")
    else:
        print("[+] Testfilen har tagits bort eller flyttats.")

except Exception as e:
    print(f"[!] Filen kunde inte skapas eller läsas: {e}")
