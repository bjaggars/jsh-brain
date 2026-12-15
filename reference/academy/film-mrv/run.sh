#!/bin/sh
# usage: run.sh agent|home ops/x.json [ALLOW_FN]
cd /home/claude/mrvfilm
curl -s -o /dev/null http://127.0.0.1:5173/ || { (cd /home/claude/myhomevault && nohup npx vite --host 127.0.0.1 --port 5173 >/tmp/vite.log 2>&1 &); sleep 7; }
if [ "$1" = agent ]; then FILMSET_PASSWORD="$(cat .pw)" python3 login.py >/dev/null 2>&1; S=state.json; C=${CAPDIR:-cap}; elif [ "$1" = home ]; then S=state.home.json; C=${CAPDIR:-caph}; else S=state.$1.json; C=${CAPDIR:-capc}; fi
mkdir -p $C
STATE=$S CAP=$C NOW=${NOW:-2026-12-17T08:40:00} ALLOW_FN="$3" timeout 280 python3 shoot.py "$2" 2>&1 | grep -E "${SHOW:-NOBOX|ERR|URL}" | cut -c1-${W:-420}
