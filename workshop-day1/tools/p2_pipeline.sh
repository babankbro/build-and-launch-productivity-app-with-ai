#!/bin/bash
B="/d/work/CEAI/Build-and-Launch-Productivity-App-with-AI/workshop-day1"
W="$B/p2-room-schedule"
for n in 01 02 03 04 05 06 07 08 09 10; do
  mode=""; [ "$n" = "01" ] && mode="new"
  "$B/tools/run.sh" "$W" "p2-$n" "$B/prompts/p2/$n.txt" $mode
  rm -rf "$B/steps/p2-$n"; mkdir -p "$B/steps/p2-$n"; cp -r "$W"/. "$B/steps/p2-$n"/ 2>/dev/null
  echo "$n done $(cat $B/logs/p2-$n.meta.txt)"
done
echo ALLDONE
