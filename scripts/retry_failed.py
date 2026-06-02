import json, sys, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.gemini_api import generate_image

with open("output/gemini_prompts.json", encoding="utf-8") as f:
    prompts = json.load(f)

failed = [k for k, s in prompts.items()
          if not os.path.exists(f"output/sections/{s['filename']}")]

print(f"Regenerating {len(failed)} failed sections: {failed}\n")

ok = 0
for i, key in enumerate(failed, 1):
    s = prompts[key]
    out = f"output/sections/{s['filename']}"
    print(f"[{i}/{len(failed)}] {key}")
    r = generate_image(s["prompt"], out, s["width"], s["height"])
    if r:
        ok += 1
    else:
        print(f"  FAILED again: {key}")
    if i < len(failed):
        time.sleep(3)

print(f"\nDone: {ok}/{len(failed)}")
