#!/bin/bash
echo "==========================================" 
echo " SYSTEMINFO" 
echo "=========================================="
 
echo "Aktuell användare:"
echo $USER

echo "macOS version"
sw_vers

echo "aktiva processer"
ps aux

echo "kernel som används:"
uname -r

echo "Lista inklusive gömda filer:"
pwd
ls -la

echo "Googles DNS samt nätverksvägen till domänen:"
dig @8.8.8.8 google.com
traceroute google.com

echo "================================"
echo "     INSAMLING KLAR!"
echo "================================"
