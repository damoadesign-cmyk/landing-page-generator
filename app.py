from flask import Flask, render_template, jsonify, request, send_from_directory, Response
import json, re, base64, os
from pathlib import Path
from dotenv import load_dotenv
import requests as req

load_dotenv()

BASE_DIR   = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
STATE_FILE = OUTPUT_DIR / "page_state.json"
GEMINI_KEY     = os.getenv("GEMINI_API_KEY", "")
GEMINI_URL     = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
GEMINI_IMG_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-image:generateContent"

app = Flask(__name__)


# ── 기본 페이지 상태 생성 ──────────────────────────────────────
def default_state():
    brief_path = OUTPUT_DIR / "structured_brief.json"
    brief = json.loads(brief_path.read_text(encoding="utf-8")) if brief_path.exists() else {}

    c = brief.get("brand_colors", {})
    u = brief.get("urgency", {})
    p = brief.get("price", {})

    return {
        "style": {
            "preset": brief.get("style_preset", "minimal"),
            "primary":    c.get("primary",   "#2563EB"),
            "secondary":  c.get("secondary", "#60A5FA"),
            "accent":     c.get("accent",    "#F59E0B"),
            "background": "#FFFFFF",
            "text":       "#1F2937",
        },
        "sections": [
            {"id":"s01","key":"hero","title":"01. Hero","visible":True,"fields":{
                "badge":       u.get("value","선착순 100명"),
                "headline":    "광고비 50% 줄이고\n매출 2배 올리는 AI 마케팅",
                "subheadline": "스마트스토어 셀러를 위한 24시간 자동 최적화 시스템",
                "cta":         "지금 시작하기 →",
            }},
            {"id":"s02","key":"pain","title":"02. Pain","visible":True,"fields":{
                "intro": "혹시 이런 고민 하고 계신가요?",
                "p1":"매달 광고비 100만원 쓰는데 매출은 제자리",
                "p2":"광고 세팅에 하루 2시간, 본업은 뒷전",
                "p3":"ROAS 떨어지면 불안해서 밤에 잠도 못 자고",
                "hook":"혼자 고민하지 마세요. 90%가 같은 문제로 힘들어합니다.",
            }},
            {"id":"s03","key":"problem","title":"03. Problem","visible":True,"fields":{
                "hook":    "광고가 안 되는 건\n당신 탓이 아닙니다",
                "r1":      "광고 플랫폼 알고리즘은 매일 바뀝니다",
                "r2":      "전문가도 예측 못하는 변화를 혼자 대응하기란 불가능",
                "r3":      "결국 '감'이 아닌 '시스템'이 필요한 거죠",
                "reframe": "문제는 당신의 실력이 아닌, 방법론의 부재입니다",
            }},
            {"id":"s04","key":"story","title":"04. Story","visible":True,"fields":{
                "before":  "저도 6개월 전까지 매일 광고 지표 보며 스트레스 받았습니다",
                "turning": "그러다 AI 자동화 시스템을 도입했고",
                "after":   "지금은 AI가 알아서 최적화하고, 저는 상품 개발에만 집중합니다",
                "proof":   "3개월 만에 광고비 43% 절감, 매출은 1.8배",
            }},
            {"id":"s05","key":"solution","title":"05. Solution","visible":True,"fields":{
                "intro":    "그래서 만들었습니다",
                "product":  "AI 마케팅 자동화",
                "oneliner": "광고비 50% 절감하는 AI 기반 마케팅 최적화 시스템",
                "target":   "스마트스토어 셀러 전용",
            }},
            {"id":"s06","key":"how","title":"06. How It Works","visible":True,"fields":{
                "title":"이렇게 작동합니다",
                "s1_num":"01","s1_title":"광고 계정 연동","s1_desc":"스마트스토어 광고 계정을 3분 만에 연결",
                "s2_num":"02","s2_title":"AI 분석 시작",  "s2_desc":"데이터 패턴 학습해 최적 입찰가 자동 설정",
                "s3_num":"03","s3_title":"24시간 자동화",  "s3_desc":"광고를 실시간으로 자동 조정, 낭비 없이 운영",
            }},
            {"id":"s07","key":"proof","title":"07. Social Proof","visible":True,"fields":{
                "n1":"1,243명","l1":"누적 사용자",
                "n2":"43%",    "l2":"평균 광고비 절감",
                "n3":"4.8점",  "l3":"평균 만족도",
                "rn1":"김○○ · 스마트스토어 셀러",  "rt1":"3개월 만에 광고비를 반으로 줄였습니다. 정말 효과있네요.",
                "rn2":"이○○ · 의류 쇼핑몰 운영",  "rt2":"광고 볼 시간에 상품 기획에 집중하니 전체 매출이 올랐어요.",
                "rn3":"박○○ · 뷰티 브랜드 대표",  "rt3":"ROAS가 2배 올랐습니다. 자동화가 이런 거구나 처음 느꼈어요.",
            }},
            {"id":"s08","key":"authority","title":"08. Authority","visible":True,"fields":{
                "intro":"만든 사람을 소개합니다",
                "name":"김마케팅","job":"전 네이버 광고팀 출신 · AI 마케팅 전문가",
                "bio":"10년간 스마트스토어 광고를 분석하고 최적화해왔습니다. 수백 개의 셀러 계정을 관리하며 쌓은 데이터로 이 시스템을 만들었습니다.",
                "c1":"전 네이버 쇼핑 광고팀 5년 근무",
                "c2":"누적 관리 광고비 50억+",
                "c3":"AI 마케팅 특허 보유",
            }},
            {"id":"s09","key":"benefits","title":"09. Benefits","visible":True,"fields":{
                "title":"이런 혜택을 드립니다",
                "b1":"24시간 AI 자동 광고 최적화",
                "b2":"실시간 ROAS 대시보드",
                "b3":"키워드 자동 발굴 및 입찰 관리",
                "b4":"경쟁사 광고 분석 리포트",
                "b5":"월간 성과 리포트 자동 발송",
                "bo1":"1:1 온보딩 컨설팅 (20만원 상당)",
                "bo2":"광고 세팅 가이드 PDF",
                "total":"총 가치 49만원 → 오늘만 99,000원",
            }},
            {"id":"s10","key":"risk","title":"10. Risk Removal","visible":True,"fields":{
                "badge":"30일 환불 보장",
                "desc":"사용 후 만족하지 못하시면 전액 환불해드립니다. 이유 묻지 않습니다.",
                "q1":"계약 기간이 있나요?",   "a1":"없습니다. 월 단위 구독이라 언제든 해지 가능합니다.",
                "q2":"IT 지식이 없어도 되나요?","a2":"네. 클릭 몇 번으로 연동 완료됩니다.",
                "q3":"어떤 플랫폼을 지원하나요?","a3":"네이버 쇼핑, 카카오, 구글 광고를 지원합니다.",
            }},
            {"id":"s11","key":"compare","title":"11. Comparison","visible":True,"fields":{
                "q":   "어떤 삶을 선택하시겠습니까?",
                "wo1":"매일 수동으로 광고 조정","wo2":"광고비 낭비 계속",
                "wo3":"경쟁사에 뒤처짐",       "wo4":"스트레스와 피로 누적",
                "w1": "AI가 24시간 자동 최적화","w2": "평균 광고비 43% 절감",
                "w3": "경쟁사보다 빠른 대응",   "w4": "본업에 집중할 여유",
            }},
            {"id":"s12","key":"target","title":"12. Target Filter","visible":True,"fields":{
                "r1":"월 광고비 50만원 이상 쓰시는 분","r2":"광고 최적화에 시간 뺏기는 분",
                "r3":"ROAS를 높이고 싶은 분",          "r4":"스마트스토어 매출을 키우고 싶은 분",
                "n1":"월 광고비 10만원 이하",           "n2":"직접 배워서 하고 싶은 분",
                "n3":"즉각적인 마법을 기대하는 분",
            }},
            {"id":"s13","key":"cta","title":"13. Final CTA","visible":True,"fields":{
                "headline":  "지금 바로 시작하세요",
                "sub":       f"{u.get('value','선착순 100명')} 50% 할인 — 마감 임박",
                "original":  p.get("original","199,000원"),
                "price":     p.get("discounted","99,000원"),
                "period":    f"/ {p.get('period','월')}",
                "cta":       "지금 시작하기 →",
                "urgency":   f"{u.get('value','선착순 100명')}만 이 가격에 이용 가능합니다",
                "closing":   "결제 후 즉시 사용 · 언제든 해지 가능 · 30일 환불 보장",
            }},
        ],
    }


def load_state():
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    s = default_state()
    save_state(s)
    return s


def save_state(state):
    OUTPUT_DIR.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


# ── 라우트 ─────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state")
def api_get():
    return jsonify(load_state())


@app.route("/api/state", methods=["POST"])
def api_save():
    save_state(request.get_json(force=True))
    return jsonify({"ok": True})


@app.route("/api/reset", methods=["POST"])
def api_reset():
    s = default_state()
    save_state(s)
    return jsonify(s)


@app.route("/api/export/html", methods=["POST"])
def export_html():
    html = request.get_json(force=True).get("html", "")
    return Response(
        html, mimetype="text/html; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="landing_page.html"'},
    )


@app.route("/output/<path:filename>")
def serve_output(filename):
    return send_from_directory(OUTPUT_DIR, filename)


# ── 이미지 업로드 + Gemini 섹션 재생성 ────────────────────────
UPLOADS_DIR  = OUTPUT_DIR / "uploads"
SECTIONS_DIR = OUTPUT_DIR / "sections"

SECTION_SPECS = {
    "hero":      {"height": 800,  "desc": "hero section with large product showcase, gradient background, headline area, CTA button"},
    "pain":      {"height": 600,  "desc": "pain points section with empathy cards, light gray background"},
    "problem":   {"height": 500,  "desc": "problem definition section, white background, numbered reasons"},
    "story":     {"height": 700,  "desc": "before/after transformation story section"},
    "solution":  {"height": 400,  "desc": "solution introduction section with centered product display"},
    "how":       {"height": 600,  "desc": "how it works section with 3-step horizontal process"},
    "proof":     {"height": 800,  "desc": "social proof section with statistics and testimonial cards"},
    "authority": {"height": 500,  "desc": "authority section with profile photo and credentials"},
    "benefits":  {"height": 700,  "desc": "benefits and bonus section with checklist items"},
    "risk":      {"height": 500,  "desc": "risk removal section with guarantee badge and FAQ"},
    "compare":   {"height": 400,  "desc": "comparison section, two columns without vs with"},
    "target":    {"height": 400,  "desc": "target filter section, recommended vs not recommended"},
    "cta":       {"height": 600,  "desc": "final call-to-action section with price display and CTA button"},
}


@app.route("/api/upload-image", methods=["POST"])
def upload_image():
    """이미지 저장만 (미리보기용)"""
    if "image" not in request.files:
        return jsonify({"error": "no file"}), 400
    img   = request.files["image"]
    secid = request.form.get("section_id", "misc")
    if not img.filename:
        return jsonify({"error": "empty filename"}), 400

    UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
    ext  = Path(img.filename).suffix.lower() or ".jpg"
    name = f"{secid}{ext}"
    path = UPLOADS_DIR / name
    img.save(str(path))
    return jsonify({"url": f"/output/uploads/{name}"})


@app.route("/api/regen-section", methods=["POST"])
def regen_section():
    """제품 사진 + Gemini로 섹션 이미지 재생성"""
    if "image" not in request.files:
        return jsonify({"error": "no image"}), 400

    img        = request.files["image"]
    sec_key    = request.form.get("sec_key", "hero")
    style      = request.form.get("style", "minimal")
    primary    = request.form.get("primary", "#2563EB")
    accent     = request.form.get("accent",  "#F59E0B")

    img_bytes = img.read()
    img_b64   = base64.b64encode(img_bytes).decode()
    mime      = img.content_type or "image/jpeg"

    spec   = SECTION_SPECS.get(sec_key, SECTION_SPECS["hero"])
    width  = 1200
    height = spec["height"]
    desc   = spec["desc"]

    prompt = f"""You are a professional Korean e-commerce landing page designer.

Using the provided product image, create a PHOTOREALISTIC professional landing page section image.

STRICT REQUIREMENTS:
- Exact dimensions: {width}x{height} pixels
- Full bleed: content fills entire canvas with NO margins or white borders
- Style preset: {style} — modern, clean Korean advertising quality
- Primary color: {primary} | Accent color: {accent}
- MUST prominently feature/showcase the product from the uploaded image
- Section type: {desc}
- Korean text placeholder areas should be visible (clean boxes or overlay zones)
- Photography quality: Sulwhasoo / Laneige / Amorepacific advertising level
- NOT illustration, NOT cartoon — photorealistic only

The product in the image should be naturally integrated into the section layout as the main visual element."""

    # Gemini image generation (이미지 입력 + 이미지 출력)
    payload = {
        "contents": [{
            "parts": [
                {"inline_data": {"mime_type": mime, "data": img_b64}},
                {"text": prompt}
            ]
        }],
        "generationConfig": {
            "responseModalities": ["IMAGE", "TEXT"]
        }
    }

    # 여러 모델 순서대로 시도
    models = ["gemini-3.1-flash-image", "gemini-2.5-flash-image", "gemini-3-pro-image-preview"]
    result_bytes = None
    last_error   = ""

    for model in models:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={GEMINI_KEY}"
        try:
            r = req.post(url, json=payload, timeout=180)
            if r.status_code == 200:
                data = r.json()
                parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
                for p in parts:
                    if "inlineData" in p:
                        result_bytes = base64.b64decode(p["inlineData"]["data"])
                        break
                if result_bytes:
                    break
            else:
                last_error = f"{model}: {r.status_code} {r.text[:200]}"
        except Exception as e:
            last_error = f"{model}: {e}"

    if not result_bytes:
        # Fallback: Pollinations (이미지 분석 후 텍스트→이미지)
        result_bytes = _pollinations_fallback(img_b64, mime, sec_key, spec, style, primary, accent, width, height)

    if not result_bytes:
        return jsonify({"error": "생성 실패", "detail": last_error}), 500

    # 결과 저장
    SECTIONS_DIR.mkdir(parents=True, exist_ok=True)
    out_name = f"regen_{sec_key}.png"
    out_path = SECTIONS_DIR / out_name

    from PIL import Image
    import io
    img_obj = Image.open(io.BytesIO(result_bytes)).convert("RGB")
    img_obj = img_obj.resize((width, height), Image.Resampling.LANCZOS)
    img_obj.save(str(out_path), "PNG")

    import time
    return jsonify({"url": f"/output/sections/{out_name}?t={int(time.time())}"})


def _pollinations_fallback(img_b64, mime, sec_key, spec, style, primary, accent, width, height):
    """Gemini 실패 시 — Vision으로 제품 분석 후 Pollinations로 생성"""
    # 1) Gemini Vision으로 제품 분석 (텍스트 모델, 무료)
    analysis_payload = {
        "contents": [{"parts": [
            {"inline_data": {"mime_type": mime, "data": img_b64}},
            {"text": "Describe this product for image generation in English: product type, colors, materials, style, target audience. Max 80 words."}
        ]}],
        "generationConfig": {"maxOutputTokens": 120}
    }
    product_desc = "professional product"
    try:
        r = req.post(f"{GEMINI_URL}?key={GEMINI_KEY}", json=analysis_payload, timeout=30)
        if r.status_code == 200:
            product_desc = r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception:
        pass

    # 2) Pollinations로 생성
    import urllib.parse
    prompt_text = (
        f"Professional Korean landing page {spec['desc']}, {width}x{height}px, "
        f"{style} design style, primary color {primary}, accent {accent}, "
        f"featuring product: {product_desc[:200]}, "
        "photorealistic NOT illustration, full bleed no margins, high quality advertising"
    )
    encoded = urllib.parse.quote(prompt_text[:450])
    poll_url = f"https://image.pollinations.ai/prompt/{encoded}?width={width}&height={height}&model=flux&nologo=true"
    try:
        r = req.get(poll_url, timeout=120)
        if r.status_code == 200 and len(r.content) > 5000:
            return r.content
    except Exception:
        pass
    return None


# ── AI 자동 생성 ───────────────────────────────────────────────
@app.route("/api/generate", methods=["POST"])
def api_generate():
    product   = request.form.get("product", "")
    oneliner  = request.form.get("oneliner", "")
    target    = request.form.get("target", "")
    problem   = request.form.get("problem", "")
    benefit   = request.form.get("benefit", "")
    orig_p    = request.form.get("orig_price", "")
    disc_p    = request.form.get("disc_price", "")
    period    = request.form.get("period", "월")
    urgency   = request.form.get("urgency", "")
    style     = request.form.get("style", "minimal")

    parts = []
    if "image" in request.files:
        img = request.files["image"]
        if img and img.filename:
            img_b64 = base64.b64encode(img.read()).decode()
            mime    = img.content_type or "image/jpeg"
            parts.append({"inline_data": {"mime_type": mime, "data": img_b64}})

    has_text = any([product, oneliner, target, problem, benefit])
    img_note = "첨부된 이미지를 면밀히 분석하여 제품의 특성·용도·품질·타겟 고객을 파악하고 카피 전반에 반영하세요." if parts else ""
    info_block = f"""
[제품 정보]
제품명: {product or "(이미지에서 파악)"}
한줄 설명: {oneliner or "(이미지에서 파악)"}
타겟: {target or "(이미지에서 파악)"}
핵심 문제: {problem or "(이미지에서 파악)"}
핵심 혜택: {benefit or "(이미지에서 파악)"}
가격: 정가 {orig_p or "미정"} → 할인가 {disc_p or "미정"} (/{period})
긴급성: {urgency or "한정 특가"}""" if (has_text or not parts) else "(이미지만으로 제품 정보를 직접 파악하세요)"

    prompt = f"""당신은 한국 온라인 마케팅 전문가입니다.
아래 제품 정보를 바탕으로 고전환 상세페이지 13개 섹션의 카피를 JSON으로 작성해주세요.
{img_note}
{info_block}

[출력 형식 - 반드시 아래 JSON만 반환]
{{
  "hero":      {{"badge":"","headline":"(\\n으로 줄바꿈)","subheadline":"","cta":""}},
  "pain":      {{"intro":"","points":["","",""],"hook":""}},
  "problem":   {{"hook":"(\\n 줄바꿈 가능)","reasons":["","",""],"reframe":""}},
  "story":     {{"before":"","turning":"","after":"","proof":""}},
  "solution":  {{"intro":"","product":"{product}","oneliner":"","target":""}},
  "how":       {{"title":"","steps":[{{"num":"01","title":"","desc":""}},{{"num":"02","title":"","desc":""}},{{"num":"03","title":"","desc":""}}]}},
  "proof":     {{"stats":[{{"num":"","label":""}},{{"num":"","label":""}},{{"num":"","label":""}}],"reviews":[{{"name":"","text":""}},{{"name":"","text":""}},{{"name":"","text":""}}]}},
  "authority": {{"intro":"","name":"","job":"","bio":"","creds":["","",""]}},
  "benefits":  {{"title":"","list":["","","","",""],"bonus":["",""],"total":""}},
  "risk":      {{"badge":"","desc":"","faq":[{{"q":"","a":""}},{{"q":"","a":""}},{{"q":"","a":""}}]}},
  "compare":   {{"without":["","","",""],"with":["","","",""],"question":""}},
  "target":    {{"rec":["","","",""],"nrec":["","",""]}},
  "cta":       {{"headline":"","sub":"","cta":"","urgency":"","closing":""}}
}}

작성 원칙: 자연스러운 한국어 구어체, 감정→논리 순서, 구체적 숫자, 짧은 문장, 번역투 금지"""

    parts.append({"text": prompt})

    payload = {
        "contents": [{"parts": parts}],
        "generationConfig": {"temperature": 0.8, "maxOutputTokens": 8192},
    }

    try:
        res = req.post(f"{GEMINI_URL}?key={GEMINI_KEY}", json=payload, timeout=120)
        if res.status_code != 200:
            return jsonify({"error": f"Gemini {res.status_code}", "detail": res.text[:400]}), 500

        raw = res.json()["candidates"][0]["content"]["parts"][0]["text"]
        copy = _parse_json(raw)
        state = _build_state(copy, product, orig_p, disc_p, period, urgency, style)
        save_state(state)
        return jsonify(state)

    except Exception as e:
        import traceback; traceback.print_exc()
        return jsonify({"error": str(e)}), 500


def _parse_json(text):
    try:
        return json.loads(text)
    except Exception:
        pass
    m = re.search(r"```(?:json)?\s*([\s\S]*?)\s*```", text)
    if m:
        return json.loads(m.group(1))
    m = re.search(r"\{[\s\S]*\}", text)
    if m:
        return json.loads(m.group(0))
    raise ValueError("JSON 파싱 실패")


def _build_state(c, product, orig_p, disc_p, period, urgency, style):
    h  = c.get("hero",      {})
    pa = c.get("pain",      {})
    pr = c.get("problem",   {})
    st = c.get("story",     {})
    so = c.get("solution",  {})
    hw = c.get("how",       {})
    pf = c.get("proof",     {})
    au = c.get("authority", {})
    be = c.get("benefits",  {})
    ri = c.get("risk",      {})
    co = c.get("compare",   {})
    ta = c.get("target",    {})
    ct = c.get("cta",       {})

    def lst(obj, key, n): v = obj.get(key, []); return (v + [""]*n)[:n]

    pts  = lst(pa, "points",  3)
    reas = lst(pr, "reasons", 3)
    steps= lst(hw, "steps",   3)
    stats= lst(pf, "stats",   3)
    revs = lst(pf, "reviews", 3)
    creds= lst(au, "creds",   3)
    blist= lst(be, "list",    5)
    bonus= lst(be, "bonus",   2)
    faq  = lst(ri, "faq",     3)
    wo   = lst(co, "without", 4)
    wi   = lst(co, "with",    4)
    rec  = lst(ta, "rec",     4)
    nrec = lst(ta, "nrec",    3)

    PALETTE = {
        "minimal":   {"primary":"#2563EB","secondary":"#60A5FA","accent":"#F59E0B"},
        "sales":     {"primary":"#DC2626","secondary":"#F97316","accent":"#FBBF24"},
        "premium":   {"primary":"#1F2937","secondary":"#374151","accent":"#D4AF37"},
        "community": {"primary":"#7C3AED","secondary":"#A78BFA","accent":"#EC4899"},
    }
    pal = PALETTE.get(style, PALETTE["minimal"])

    def sv(d, k, fb=""): return d.get(k, fb) if isinstance(d, dict) else fb
    def step(s, k): return sv(s, k) if isinstance(s, dict) else ""
    def stat(s, k): return sv(s, k) if isinstance(s, dict) else ""
    def rev(r,  k): return sv(r,  k) if isinstance(r,  dict) else ""
    def fq(f,   k): return sv(f,  k) if isinstance(f,  dict) else ""

    return {
        "style": {"preset": style, **pal, "background": "#FFFFFF", "text": "#1F2937"},
        "sections": [
            {"id":"s01","key":"hero","title":"01. Hero","visible":True,"fields":{
                "badge": sv(h,"badge", urgency or "한정 특가"),
                "headline": sv(h,"headline",""),
                "subheadline": sv(h,"subheadline",""),
                "cta": sv(h,"cta","지금 시작하기 →"),
            }},
            {"id":"s02","key":"pain","title":"02. Pain","visible":True,"fields":{
                "intro": sv(pa,"intro","혹시 이런 고민 하고 계신가요?"),
                "p1": pts[0], "p2": pts[1], "p3": pts[2],
                "hook": sv(pa,"hook",""),
            }},
            {"id":"s03","key":"problem","title":"03. Problem","visible":True,"fields":{
                "hook": sv(pr,"hook",""),
                "r1": reas[0], "r2": reas[1], "r3": reas[2],
                "reframe": sv(pr,"reframe",""),
            }},
            {"id":"s04","key":"story","title":"04. Story","visible":True,"fields":{
                "intro": "변화 스토리",
                "before": sv(st,"before",""),
                "turning": sv(st,"turning",""),
                "after": sv(st,"after",""),
                "proof": sv(st,"proof",""),
            }},
            {"id":"s05","key":"solution","title":"05. Solution","visible":True,"fields":{
                "intro": sv(so,"intro","그래서 만들었습니다"),
                "product": sv(so,"product", product),
                "oneliner": sv(so,"oneliner",""),
                "target": sv(so,"target",""),
            }},
            {"id":"s06","key":"how","title":"06. How It Works","visible":True,"fields":{
                "title": sv(hw,"title","이렇게 작동합니다"),
                "s1_num": step(steps[0],"num"), "s1_title": step(steps[0],"title"), "s1_desc": step(steps[0],"desc"),
                "s2_num": step(steps[1],"num"), "s2_title": step(steps[1],"title"), "s2_desc": step(steps[1],"desc"),
                "s3_num": step(steps[2],"num"), "s3_title": step(steps[2],"title"), "s3_desc": step(steps[2],"desc"),
            }},
            {"id":"s07","key":"proof","title":"07. Social Proof","visible":True,"fields":{
                "n1": stat(stats[0],"num"),  "l1": stat(stats[0],"label"),
                "n2": stat(stats[1],"num"),  "l2": stat(stats[1],"label"),
                "n3": stat(stats[2],"num"),  "l3": stat(stats[2],"label"),
                "rn1": rev(revs[0],"name"),  "rt1": rev(revs[0],"text"),
                "rn2": rev(revs[1],"name"),  "rt2": rev(revs[1],"text"),
                "rn3": rev(revs[2],"name"),  "rt3": rev(revs[2],"text"),
            }},
            {"id":"s08","key":"authority","title":"08. Authority","visible":True,"fields":{
                "intro": sv(au,"intro","만든 사람을 소개합니다"),
                "name": sv(au,"name",""), "job": sv(au,"job",""),
                "bio": sv(au,"bio",""),
                "c1": creds[0], "c2": creds[1], "c3": creds[2],
            }},
            {"id":"s09","key":"benefits","title":"09. Benefits","visible":True,"fields":{
                "title": sv(be,"title","이런 혜택을 드립니다"),
                "b1": blist[0], "b2": blist[1], "b3": blist[2], "b4": blist[3], "b5": blist[4],
                "bo1": bonus[0], "bo2": bonus[1],
                "total": sv(be,"total",""),
            }},
            {"id":"s10","key":"risk","title":"10. Risk Removal","visible":True,"fields":{
                "badge": sv(ri,"badge","30일 환불 보장"),
                "desc": sv(ri,"desc",""),
                "q1": fq(faq[0],"q"), "a1": fq(faq[0],"a"),
                "q2": fq(faq[1],"q"), "a2": fq(faq[1],"a"),
                "q3": fq(faq[2],"q"), "a3": fq(faq[2],"a"),
            }},
            {"id":"s11","key":"compare","title":"11. Comparison","visible":True,"fields":{
                "wo1":wo[0],"wo2":wo[1],"wo3":wo[2],"wo4":wo[3],
                "w1": wi[0],"w2": wi[1],"w3": wi[2],"w4": wi[3],
                "q": sv(co,"question","어떤 삶을 선택하시겠습니까?"),
            }},
            {"id":"s12","key":"target","title":"12. Target Filter","visible":True,"fields":{
                "r1":rec[0],"r2":rec[1],"r3":rec[2],"r4":rec[3],
                "n1":nrec[0],"n2":nrec[1],"n3":nrec[2],
            }},
            {"id":"s13","key":"cta","title":"13. Final CTA","visible":True,"fields":{
                "headline": sv(ct,"headline","지금 바로 시작하세요"),
                "sub": sv(ct,"sub",""),
                "original": orig_p, "price": disc_p, "period": f"/ {period}",
                "cta": sv(ct,"cta","지금 시작하기 →"),
                "urgency": sv(ct,"urgency",""),
                "closing": sv(ct,"closing","결제 후 즉시 사용 · 언제든 해지 가능 · 30일 환불 보장"),
            }},
        ],
    }


if __name__ == "__main__":
    OUTPUT_DIR.mkdir(exist_ok=True)
    port = int(os.environ.get("PORT", 5000))
    print(f"\n  상세페이지 에디터 →  http://localhost:{port}\n")
    app.run(host="0.0.0.0", debug=False, port=port)
