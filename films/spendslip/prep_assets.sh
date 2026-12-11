#!/bin/bash
# Pull clean app screens + wordmark from the original promo video.
SRC="$1"; D=assets/screens
grab(){ ffmpeg -v error -y -ss "$2" -i "$SRC" -frames:v 1 -vf "crop=343:738:431:102" "$D/$1.png"; }
grab home_txn 25; grab home_summary 45; grab add_sheet 64; grab scan_camera 73; grab scan_result 80
grab voice 86; grab voice_result 92; grab rep_today 100; grab rep_week 106; grab rep_month 111
grab budget_plan 120; grab budget_review 127; grab debts 140; grab split 155
grab receipt 167; grab group 175; grab business 192; grab cash 203; grab card 208
grab badges 224; grab language 231; grab pin 240
ffmpeg -v error -y -ss 250 -i "$SRC" -frames:v 1 -vf "crop=800:170:560:262" assets/wordmark_src.png
python3 fix_screens.py
