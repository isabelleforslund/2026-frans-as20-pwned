#!/bin/bash
echo "=========================================="
echo "          SYSTEM SECURITY CHECK"
echo "=========================================="

echo ""
echo "1. AKTUELL ANVÄNDARE"
echo "------------------------------------------"
whoami

echo ""
echo "2. ANVÄNDARE MED SHELL"
echo "------------------------------------------"
cat /etc/passwd | grep "sh$"

echo ""
echo "3. SYSTEMINFORMATION"
echo "------------------------------------------"
uname -a

echo ""
echo "4. AKTIVA SSH-PROCESSER"
echo "------------------------------------------"
ps aux | grep "[s]sh"

echo ""
echo "5. BRANDVÄGG"
echo "------------------------------------------"
/usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate

echo ""
echo "=========================================="
echo "          SECURITY CHECK KLAR!"
echo "=========================================="
