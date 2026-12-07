#!/bin/bash
# usage: run.sh <workdir> <label> <promptfile> [new]   -> runs one real prompt in Antigravity CLI, saves reply
B="/d/work/CEAI/Build-and-Launch-Productivity-App-with-AI/workshop-day1"
cd "$1" || exit 1
cont="-c"; [ "$4" = "new" ] && cont=""
start=$(date +%s)
agy $cont -p "$(cat "$3")" --model "Gemini 4 Neon (High)" --print-timeout 12m --log-file "$B/logs/$2.agy.log" </dev/null > "$B/logs/$2.reply.txt" 2> "$B/logs/$2.err.txt"
echo "exit=$? secs=$(( $(date +%s) - start ))" > "$B/logs/$2.meta.txt"
