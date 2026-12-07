#!/bin/bash
# Waits for the P2 pipeline, then runs exercise 1 (clone + continue) and exercise 3 (Obsidian -> own site) prompts in order.
B="/d/work/CEAI/Build-and-Launch-Productivity-App-with-AI/workshop-day1"
while ! grep -q ALLDONE "$B/logs/p2_pipeline.out" 2>/dev/null; do sleep 15; done

W="$B/p1-run"
for n in 01 02 03 04 05 06; do
  mode=""; [ "$n" = "01" ] && mode="new"
  "$B/tools/run.sh" "$W" "p1-$n" "$B/prompts/p1/$n.txt" $mode
  if [ -d "$W/my-service-guide" ]; then
    ( cd "$W/my-service-guide" && git status --short > "$B/logs/p1-$n.gitstatus.txt" 2>&1
      if [ -d node_modules ]; then npm run build > "$B/logs/p1-$n.build.txt" 2>&1
        rm -rf "$B/steps/p1-$n"; mkdir -p "$B/steps/p1-$n"; cp -r out/. "$B/steps/p1-$n"/ 2>/dev/null; fi )
  fi
  echo "p1-$n done $(cat $B/logs/p1-$n.meta.txt)"
done

W="$B/p3-my-web"
for n in 01 02 03 04 05; do
  mode=""; [ "$n" = "01" ] && mode="new"
  "$B/tools/run.sh" "$W" "p3-$n" "$B/prompts/p3/$n.txt" $mode
  rm -rf "$B/steps/p3-$n"; mkdir -p "$B/steps/p3-$n"; cp -r "$W"/. "$B/steps/p3-$n"/ 2>/dev/null
  echo "p3-$n done $(cat $B/logs/p3-$n.meta.txt)"
done
echo ALLDONE2
