#!/bin/bash
# Doppelklick im Finder: Server starten und Browser öffnen.
cd "$(dirname "$0")" || exit 1
(sleep 1 && open "http://localhost:${PORT:-8030}") &
exec python3 server.py
