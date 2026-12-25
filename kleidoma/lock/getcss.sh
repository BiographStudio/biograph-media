#!/bin/bash
# getcss.sh <αρχείο>: το τρέχον compiled Custom CSS του live
for i in 1 2 3 4 5 6; do u=$(curl -sL -A 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.0 Safari/605.1.15' "https://www.studiobiograph.com/contact" | grep -oE 'https[^"]*custom\.css'|head -1); [ -n "$u" ] && break; sleep $((i*4)); done
echo "$u" | grep -oE '[0-9]+/custom'; curl -s "$u" -o "$1"; wc -c < "$1"
