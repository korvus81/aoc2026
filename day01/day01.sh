#!/usr/bin/env bash
echo "PART 1"
echo $(( $(cat input.txt | sort | uniq -c | sort --numeric-sort | tail -n 3 | awk '{print $2}' | tr '\n' ' ' | sed 's/ / * /g') 1))
echo
echo "PART 2"
echo $(( $(cat input.txt | sort | uniq -c | sort --numeric-sort | head -n 3 | awk '{print $2}' | tr '\n' ' ' | sed 's/ / * /g') 1))
echo