#!/bin/bash

cd "$(dirname "$0")" || exit 1

if ! ls /dev/serial/by-id/*WR-S4* > /dev/null 2>&1; then
    echo "S4 not found"
    exit 1
fi

trap 'true' INT #trap 'eats' the ctrl+c
python3 s4logger.py
status=$? #$? returns exit code
trap - INT #restores the ctrl+c behavour

#if status not equal 0, fail
if [ "$status" -ne 0]; then 
    echo "Logger failed (exit code $status)"
    exit "$status" 
fi

csv=$(ls -t "session_*.csv" | head -n 1)

if [ -z "$csv"]; then 
    echo "Did not find csv to convert"
    exit 1
fi

echo "Converting to tcx"
python3 makeTCXfile.py "$csv"
echo "Upload $csv to strava"