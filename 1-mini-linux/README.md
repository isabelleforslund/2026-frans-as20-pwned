# Mina script från AS20 på frans
Bash-script samlar in grundläggande säkerhetsrelaterad systeminformation från datorn. Syftet är att få en enkel överblick över systemets användare, systeminformation, SSH-processer och brandväggsstatus
Scriptet utför följande kontroller:

Aktuell användare – visar vilket användarkonto som kör scriptet.

Användare med shell – visar användarkonton som har ett tilldelat shell.

Systeminformation – visar operativsystem, kärnversion och hårdvaruarkitektur.

Aktiva SSH-processer – kontrollerar om det finns aktiva SSH-processer.

Brandvägg – kontrollerar om brandväggen är aktiverad.

Köra scriptet

chmod +x script1.sh
./script1.sh

Vid testkörningen identifierades användaren som dt. Systemet rapporterades som macOS med ARM64-arkitektur. Brandväggen var aktiverad och inga aktiva SSH-processer visades.
