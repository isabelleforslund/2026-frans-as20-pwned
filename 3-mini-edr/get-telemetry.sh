#!/bin/bash

echo "=== macOS säkerhetsloggar ==="
echo "Letar efter säkerhetsrelaterade händelser..."
echo ""

log show --last 1h --style compact --predicate 'process == "XProtectService" OR process == "XProtect" OR process == "syspolicyd"' 2>/dev/null | tail -30

echo ""
echo "=== Slut på loggutskrift ==="
