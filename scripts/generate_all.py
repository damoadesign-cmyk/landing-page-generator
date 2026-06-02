import json, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.gemini_api import generate_image

os.makedirs("output/sections", exist_ok=True)

with open("output/gemini_prompts.json", encoding="utf-8") as f:
    prompts = json.load(f)

total = len(prompts)
ok = 0
for i, (key, s) in enumerate(prompts.items(), 1):
    out = f"output/sections/{s['filename']}"
    if os.path.exists(out):
        print(f"[{i}/{total}] Skip (exists): {key}")
        ok += 1
        continue
    print(f"[{i}/{total}] Generating: {key}")
    r = generate_image(s["prompt"], out, s["width"], s["height"])
    if r:
        ok += 1
    else:
        print(f"  FAILED: {key}")
    if i < total:
        time.sleep(2)

print(f"\nDone: {ok}/{total}")
