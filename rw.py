import json
import os
import re
import sys

# ================= CONFIGURATION =================
TRANSLATIONS = "translations.json"
# =================================================

# Dialogue line: optional indent, optional speaker, one quoted string, nothing after
DIALOGUE = re.compile(r'^(\s*)(?:(\w+)\s+)?"([^"]*)"\s*$')

# A bare " that is not already escaped as \"
BARE_QUOTE = re.compile(r'(?<!\\)"')


def load_json(path: str):
    with open(path, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def atomic_write_text(path: str, text: str) -> None:
    """Write text to a temp file and os.replace() it into place."""
    d = os.path.dirname(os.path.abspath(path)) or "."
    tmp = os.path.join(d, f".tmp-{os.getpid()}-{os.path.basename(path)}")
    try:
        with open(tmp, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def safe_rpy_string(text: str) -> str:
    """
    Make text safe to embed inside a Ren'Py double-quoted string.

    - Real newlines become the two-character escape \\n
    - Bare " becomes \\" (already-escaped \\" is left alone)
    - Backslashes that are not part of an existing escape are preserved
      by escaping only quotes, not backslashes — Ren'Py already treats
      \\n, \\t, \\", \\\\ correctly, so we only need to fix unescaped quotes.
    """
    # real newlines -> \n escape
    text = text.replace("\r\n", "\n").replace("\n", "\\n")
    # escape only unescaped double quotes
    text = BARE_QUOTE.sub(r'\\"', text)
    return text


def rewrite(
    rpy_path: str,
    translations_path: str = TRANSLATIONS,
    out_path: str | None = None,
) -> dict:
    """
    Read translations.json and write a copy of rpy_path with the translated
    dialogue lines substituted in. Returns a small stats dict.
    """
    tr = load_json(translations_path)
    raw_map = tr.get("translations", {})
    by_id = {int(k): v for k, v in raw_map.items()}

    with open(rpy_path, "r", encoding="utf-8-sig", newline="") as f:
        lines = f.readlines()

    stats = {
        "total": len(by_id),
        "changed": 0,
        "skipped_out_of_range": [],
        "skipped_not_dialogue": [],
        "skipped_unchanged": 0,
        "empty": [],
        "still_chinese": [],
    }

    for line_no, new_text in by_id.items():
        if not new_text or not new_text.strip():
            stats["empty"].append(line_no)
            continue

        # Catch untranslated leftovers (still contains Han characters)
        if any("\u4e00" <= c <= "\u9fff" for c in new_text):
            stats["still_chinese"].append(line_no)

        if not (1 <= line_no <= len(lines)):
            stats["skipped_out_of_range"].append(line_no)
            continue

        old = lines[line_no - 1]
        nl = "\r\n" if old.endswith("\r\n") else "\n"
        body = old[:-len(nl)] if old.endswith(nl) else old

        m = DIALOGUE.match(body)
        if not m:
            stats["skipped_not_dialogue"].append(line_no)
            continue

        indent, speaker = m.group(1), m.group(2)
        safe = safe_rpy_string(new_text)

        if speaker:
            rebuilt = f'{indent}{speaker} "{safe}"{nl}'
        else:
            rebuilt = f'{indent}"{safe}"{nl}'

        if rebuilt == old:
            stats["skipped_unchanged"] += 1
            continue

        lines[line_no - 1] = rebuilt
        stats["changed"] += 1

    out_path = out_path or rpy_path
    atomic_write_text(out_path, "".join(lines))
    stats["out_path"] = out_path
    return stats


def print_stats(stats: dict) -> None:
    print(f"wrote {stats['out_path']}")
    print(f"  translated lines applied : {stats['changed']}/{stats['total']}")
    if stats["skipped_unchanged"]:
        print(f"  unchanged (already same) : {stats['skipped_unchanged']}")
    if stats["skipped_out_of_range"]:
        print(f"  ! out of range           : {stats['skipped_out_of_range']}")
    if stats["skipped_not_dialogue"]:
        print(f"  ! not a dialogue line    : {stats['skipped_not_dialogue']}")
    if stats["empty"]:
        print(f"  ! empty translation      : {stats['empty']}")
    if stats["still_chinese"]:
        print(f"  ! still contains Chinese : {stats['still_chinese']}")


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: rewrite.py <script.rpy> [translations.json] [out.rpy]",
              file=sys.stderr)
        return 1

    rpy = sys.argv[1]
    tr = sys.argv[2] if len(sys.argv) > 2 else TRANSLATIONS
    out = sys.argv[3] if len(sys.argv) > 3 else None

    if not os.path.isfile(rpy):
        print(f"ERROR: script not found: {rpy}", file=sys.stderr)
        return 1
    if not os.path.isfile(tr):
        print(f"ERROR: translations not found: {tr}", file=sys.stderr)
        return 1

    stats = rewrite(rpy, tr, out)
    print_stats(stats)

    # Non-zero exit if anything looks wrong (useful for CI / batch scripts)
    problem = (
        stats["skipped_out_of_range"]
        or stats["skipped_not_dialogue"]
        or stats["empty"]
        or stats["still_chinese"]
    )
    return 2 if problem else 0


if __name__ == "__main__":
    sys.exit(main())