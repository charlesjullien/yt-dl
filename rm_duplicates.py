#!/usr/bin/env python3
# dedup_mp3.py - SUPPRIME DOUBLONS MP3 (garde 1er)

import os
from pathlib import Path
from collections import defaultdict

root = Path('.')
mp3_by_name = defaultdict(list)

# 1. Collecte TOUS MP3 par nom
for mp3 in root.rglob('*.mp3'):
    name = mp3.name.lower()
    mp3_by_name[name].append(mp3)

print("🔍 Doublons trouvés :")
total_removed = 0

# 2. SUPPRIME doublons
for name, files in mp3_by_name.items():
    if len(files) > 1:
        print(f"📂 {name} ({len(files)}x)")
        first = files[0]
        print(f"   Garde: {first.name} ({first.parent.name})")
        
        for dup in files[1:]:
            print(f"   🗑️  {dup.name} ({dup.parent.name})")
            dup.unlink()
            total_removed += 1

print(f"✅ {total_removed} MP3 supprimés !")
