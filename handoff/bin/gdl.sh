#!/bin/bash
# gdl.sh ID OUTFILE  - download a Drive file; stop on quota.
id=$1; out=$2
[ -s "$out" ] && exit 0
curl -sL "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" -o "$out.part"
if head -c 2000 "$out.part" | grep -qi "quota exceeded\|<html"; then echo "FAIL/QUOTA $out"; rm -f "$out.part"; exit 1; fi
mv "$out.part" "$out"; echo "ok $(du -h "$out" | cut -f1) $out"
