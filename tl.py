import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import deque

# ================= CONFIGURATION =================
EXTRACTED_PATH  = "extracted_dia.json"
TRANSLATIONS    = "translations.json"
API_KEY         = os.environ.get("API_KEY", "")
# API_URL         = "https://logfare.ai/v1/chat/completions"
API_URL         = "https://gen.pollinations.ai/v1/chat/completions"
MODEL           = ""
TARGET_LANG     = "en"
BATCH_SIZE      = 25
REQUEST_DELAY   = 4.0
REQ_TIMEOUT     = 200
MAX_RETRIES     = 5
CONTEXT_LINES   = 4
MAX_TOKENS      = 4096
# =================================================

_FENCE_RE = re.compile(r"^\s*```(?:json)?\s*|\s*```\s*$", re.IGNORECASE | re.MULTILINE)
_TRAILING = re.compile(r",\s*([\]}])")

SYSTEM_PROMPT = """You are an expert visual novel localizer translating Simplified Chinese to natural {target}.

Rules:
1. Translate every item in "lines_to_translate".
2. Use "speaker" / "speaker_name" to infer voice, gender, register. Do NOT insert the speaker name.
3. "previous_lines_for_context" is reference only — do not re-translate or echo it.
4. Preserve every 'id' exactly. Keep '\\n', "{{...}}" tags, and inline markup intact.
5. Return ONLY a JSON array of objects with keys "id" and "text". No fences, no prose.
"""

def load_json(path):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)

def atomic_write_json(path, data):
    d = os.path.dirname(os.path.abspath(path)) or "."
    tmp = os.path.join(d, f".tmp-{os.getpid()}-{os.path.basename(path)}")
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        os.replace(tmp, path)
    except BaseException:
        try: os.unlink(tmp)
        except OSError: pass
        raise

def extract_json_array(raw):
    raw = raw.lstrip("\ufeff").strip()
    raw = _FENCE_RE.sub("", raw)
    a, b = raw.find("["), raw.rfind("]")
    if a == -1 or b <= a:
        raise ValueError(f"No JSON array found: {raw[:200]!r}")
    return json.loads(_TRAILING.sub(r"\1", raw[a:b + 1]))

def post_json(url, body, headers, timeout):
    req = urllib.request.Request(url, data=body, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} {e.reason} — {e.read().decode('utf-8','replace')[:500]}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network: {e.reason}") from e
    text = raw.decode("utf-8", "replace")
    s = text.lstrip()
    if s and s[0] not in "{[":
        raise RuntimeError(f"Non-JSON response: {text[:200]!r}")
    return json.loads(text)

def translate_batch(batch, context):
    user = {
        "previous_lines_for_context": list(context),
        "lines_to_translate": [
            {"id": it["id"], "speaker": it.get("speaker"),
             "speaker_name": it.get("speaker_name"), "text": it["text"]}
            for it in batch
        ],
    }
    body = json.dumps({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.format(target=TARGET_LANG)},
            {"role": "user",   "content": json.dumps(user, ensure_ascii=False)},
        ],
        "temperature": 0.0,
        "max_tokens": MAX_TOKENS
    }).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "vn-mtl/1.0",
    }

    expected = {it["id"] for it in batch}
    last_err = None
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            res = post_json(API_URL, body, headers, REQ_TIMEOUT)
            parsed = extract_json_array(res["choices"][0]["message"]["content"])
            got = {int(r["id"]): r["text"] for r in parsed if "id" in r and "text" in r}
            missing, extra = expected - got.keys(), got.keys() - expected
            if extra:   last_err = RuntimeError(f"unknown ids: {sorted(extra)}")
            elif missing: last_err = RuntimeError(f"missing ids: {sorted(missing)}")
            else: return got
            print(f"    [!] {last_err}; retry {attempt}/{MAX_RETRIES}")
        except Exception as e:
            last_err = e
            print(f"    [!] {e}; retry {attempt}/{MAX_RETRIES}")
        time.sleep(min(6 * attempt, 30))
    raise RuntimeError(f"batch failed: {last_err}")

def main():
    if not API_KEY:
        print("ERROR: LOGFARE_API_KEY not set.", file=sys.stderr); return 1

    data  = load_json(EXTRACTED_PATH)
    lines = data["lines"]

    done = {}
    if os.path.exists(TRANSLATIONS):
        prev = load_json(TRANSLATIONS)
        done = {int(k): v for k, v in prev.get("translations", {}).items()}

    pending = [ln for ln in lines if int(ln["id"]) not in done]
    print(f"{len(done)}/{len(lines)} done, {len(pending)} pending")
    if not pending:
        return 0

    pos = next(i for i, ln in enumerate(lines) if int(ln["id"]) == int(pending[0]["id"]))
    context = deque(maxlen=CONTEXT_LINES)
    for ln in lines[max(0, pos - CONTEXT_LINES):pos]:
        if int(ln["id"]) in done:
            context.append({"speaker": ln.get("speaker"), "en": done[int(ln["id"])]})

    total = len(pending)
    for i in range(0, total, BATCH_SIZE):
        batch = pending[i:i + BATCH_SIZE]
        hi = min(i + BATCH_SIZE, total)
        print(f"  lines {i + 1}..{hi} of {total}")
        got = translate_batch(batch, context)

        for it in batch:
            done[int(it["id"])] = got[int(it["id"])]
            context.append({"speaker": it.get("speaker"), "en": got[int(it["id"])]})

        atomic_write_json(TRANSLATIONS, {
            "source_file": data["source_file"],
            "target_lang": TARGET_LANG,
            "translations": {str(k): v for k, v in sorted(done.items())},
        })

        if hi < total:
            time.sleep(REQUEST_DELAY)

    print(f"done -> {TRANSLATIONS} ({len(done)} lines)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
