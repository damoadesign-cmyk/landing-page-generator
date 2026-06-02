"""
Pollinations.ai를 사용하여 상세페이지 섹션 이미지를 생성하는 모듈
완전 무료 - API 키 불필요
"""

import os
import time
import requests
from pathlib import Path
from typing import Optional
from PIL import Image
import io


# 섹션별 짧은 프롬프트 (URL 길이 문제 방지)
SECTION_PROMPTS = {
    "02_pain": "Korean landing page pain points section, 3 worry cards in grid, empathy design, light gray background, professional UI, no illustration",
    "08_authority": "Korean landing page authority section, professional headshot left side, credentials and bio right side, trust building design, clean layout",
    "09_benefits": "Korean landing page benefits section, checklist items with icons, bonus items with gift icons, total value display, blue accent color",
    "10_risk_removal": "Korean landing page guarantee section, trust seal badge top center, money back guarantee text, FAQ accordion below, safe secure design",
    "11_comparison": "Korean landing page comparison section, two columns without vs with product, red X marks left green checkmarks right, clear contrast",
    "12_target_filter": "Korean landing page target filter section, two columns recommended vs not recommended, green and gray theme, honest filtering design",
}


def generate_image(
    prompt: str,
    output_path: str,
    width: int = 1200,
    height: int = 800
) -> Optional[str]:
    """
    Pollinations.ai POST API로 이미지 생성합니다. (무료, API 키 불필요)
    """
    # 섹션 이름으로 짧은 프롬프트 선택
    section_key = Path(output_path).stem
    short_prompt = SECTION_PROMPTS.get(section_key)

    if short_prompt:
        final_prompt = (
            f"Professional Korean e-commerce landing page, {width}x{height}px, "
            f"photorealistic style NOT illustration, full bleed no margins, "
            f"modern clean design, blue primary color. {short_prompt}"
        )
    else:
        final_prompt = _compress_prompt(prompt, width, height)

    try:
        print(f"  Generating {width}x{height} via Pollinations.ai...")
        response = requests.post(
            "https://image.pollinations.ai/prompt",
            json={
                "prompt": final_prompt,
                "width": width,
                "height": height,
                "model": "flux",
                "nologo": True,
                "enhance": True,
            },
            timeout=120,
        )

        if response.status_code != 200 or len(response.content) < 5000:
            # POST 실패시 GET으로 재시도
            import urllib.parse
            encoded = urllib.parse.quote(final_prompt[:400])
            url = f"https://image.pollinations.ai/prompt/{encoded}?width={width}&height={height}&model=flux&nologo=true"
            response = requests.get(url, timeout=120)

        if response.status_code != 200 or len(response.content) < 5000:
            print(f"  Error: status={response.status_code}, size={len(response.content)}")
            return None

        img = Image.open(io.BytesIO(response.content)).convert("RGB")
        if img.size != (width, height):
            img = img.resize((width, height), Image.Resampling.LANCZOS)

        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        img.save(output_path, "PNG", optimize=True)

        size_kb = os.path.getsize(output_path) // 1024
        print(f"  Saved: {output_path} ({size_kb}KB)")
        return output_path

    except requests.exceptions.Timeout:
        print("  Error: Timeout (120s)")
        return None
    except Exception as e:
        print(f"  Error: {e}")
        return None


def _compress_prompt(prompt: str, width: int, height: int) -> str:
    core = prompt
    for marker in ["Layout:", "Background:"]:
        if marker in prompt:
            core = prompt[prompt.index(marker):]
            break
    base = (
        f"Korean landing page section {width}x{height}px, "
        "photorealistic NOT illustration, full bleed, modern design, "
    )
    return (base + core)[:400]


def test_api_connection() -> bool:
    print("Testing Pollinations.ai connection...")
    try:
        r = requests.get(
            "https://image.pollinations.ai/prompt/test?width=64&height=64&nologo=true",
            timeout=30
        )
        if r.status_code == 200 and len(r.content) > 1000:
            print("API connection successful! (Pollinations.ai - free, no key needed)")
            return True
        print(f"Test failed: {r.status_code}")
        return False
    except Exception as e:
        print(f"Test error: {e}")
        return False


if __name__ == "__main__":
    test_api_connection()
