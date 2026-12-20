# Övning 3 – AV/EDR malware test

## Beskrivning
Denna övning undersöker hur ett operativsystem reagerar på EICAR:s ofarliga antivirus-testfil.

Originaluppgiften är avsedd för Windows. Eftersom arbetet har utförts på macOS har skripten anpassats för Mac.

## Filer

- `av-test.py` – Identifierar operativsystemet, beräknar SHA-256, skapar EICAR-testfilen och kontrollerar om filen finns kvar.
- `get-telemetry.sh` – Hämtar säkerhetsrelaterade loggar från macOS.

## Så körs skripten

Kör Python-skriptet:

    python3 av-test.py

Kör telemetri-skriptet:

    bash get-telemetry.sh

## Resultat

Operativsystem: macOS (Darwin)

SHA-256:
275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

VirusTotal:
https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f

Testfilen skapades och fanns kvar efter kontrollen. Den kunde läsas av Python-skriptet.

Ingen AV-reaktion kunde bekräftas under testet.

macOS-loggar hämtades med get-telemetry.sh. Loggarna innehöll säkerhetsrelaterade aktiviteter från syspolicyd, men ingen bekräftad EICAR-detektion eller karantänsåtgärd kunde identifieras.

## Begränsningar

Windows Defender Event ID 1116 och 1117 kan inte hämtas från macOS. Därför är get-telemetry.sh en Mac-anpassad lösning och inte en direkt ersättning för originalets PowerShell-skript.

## Skärmdump

Se dump.png för dokumentation av testkörningen.
