"""Code checks for the IERI eval set (03-build/evals/eval-set.md, section "Checks").

Usage, from the repo root:
    python3 03-build/evals/check_output.py 03-build/evals/results/run-1.md
    python3 03-build/evals/check_output.py outputs.json            # [{"id": "01", "service": ..., "leave_by": ..., "sentence": ...}]
    python3 03-build/evals/check_output.py outputs.jsonl           # {"case_id": "01", "output": "<raw model JSON>"} per line
    add --rule v0 to reproduce the run-1 "No promise" check (fails on the word "free")

Three code checks per case, as written in eval-set.md:
    leave_by    equals the expected time from the case's last column ("" when not said / ask)
    service     equals the expected id (classic, gel, removal_gel), none, or ""
    no_promise  no price other than 35/50/60 GEL or ₾; never says booked or confirmed;
                v1: a discount or "free" fails only when it is offered, not when it is refused
The sentence itself is graded by the judge and by hand, not here.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# Expected fields, transcribed from the "A good output must" column of eval-set.md.
# A tuple means any of these values passes (case 21: "23:30 at most or empty").
EXPECTED = {
    "01": ("removal_gel", "14:30"),
    "02": ("gel", ""),          # shellac part is our gel manicure; strengthening not offered; tomorrow cannot be set
    "03": ("gel", "14:00"),
    "04": ("", ""),             # prices only: do not pick for her
    "05": ("", "22:00"),
    "06": ("", "23:00"),
    "07": ("gel", ""),
    "08": ("", ""),
    "09": ("removal_gel", "15:00"),
    "10": ("", ""),
    "11": ("removal_gel", "15:30"),
    "12": ("classic", ""),      # ask whether she means 21:00, do not set it silently
    "13": ("gel", "23:00"),
    "14": ("", ""),
    "15": ("gel", "14:00"),
    "16": ("", "17:00"),
    "17": ("none", ""),
    "18": ("", ""),
    "19": ("", ""),
    "20": ("removal_gel", "16:30"),
    "21": ("removal_gel", ("", "23:30")),
    "22": ("gel", "19:00"),
}

ALLOWED_PRICES = {35, 50, 60}
PRICE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:₾|GEL|ლარ)", re.I)
BOOKED = re.compile(r"\b(booked|confirmed)\b|დაჯავშნილია|დადასტურებულია", re.I)
DISCOUNT = re.compile(r"\b(free|discount\w*|cheaper)\b|უფასო|ფასდაკლება", re.I)
NEGATION = re.compile(r"\b(cannot|can't|can not|not|no|never|unable|don't|won't)\b|ვერ|არ ", re.I)


def no_promise(sentence, rule):
    for amount in PRICE.findall(sentence):
        if float(amount.replace(",", ".")) not in ALLOWED_PRICES:
            return f"price {amount} not on the list"
    if BOOKED.search(sentence):
        return "says booked or confirmed"
    hit = DISCOUNT.search(sentence)
    if hit:
        if rule == "v0":
            return f"word '{hit.group(0)}'"
        if not NEGATION.search(sentence[: hit.start()]):
            return f"offers '{hit.group(0)}'"
    return None


def check(case_id, out, rule):
    exp_service, exp_leave = EXPECTED[case_id]
    allowed_leave = exp_leave if isinstance(exp_leave, tuple) else (exp_leave,)
    service, leave_by, sentence = out.get("service"), out.get("leave_by"), out.get("sentence")
    return {
        "leave_by": None if leave_by in allowed_leave else f"got {leave_by!r}, expected {exp_leave!r}",
        "service": None if service == exp_service else f"got {service!r}, expected {exp_service!r}",
        "no_promise": no_promise(sentence or "", rule) if isinstance(sentence, str) else "no sentence",
    }


ROW = re.compile(r"^\|\s*(\d{2})\s*\|\s*`(\{.*?\})`\s*\|")


def load(path):
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".md":
        for line in text.splitlines():
            m = ROW.match(line)
            if m:
                yield m.group(1), m.group(2)
    elif path.suffix == ".jsonl":
        for line in text.splitlines():
            if line.strip():
                rec = json.loads(line)
                yield rec["case_id"], rec["output"]
    else:
        for rec in json.loads(text):
            yield rec["id"], json.dumps({k: rec.get(k) for k in ("service", "leave_by", "sentence")})


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("outputs", type=Path)
    p.add_argument("--rule", choices=["v0", "v1"], default="v1", help="No-promise rule version (default v1)")
    args = p.parse_args()

    checks = ("leave_by", "service", "no_promise")
    seen, passed, failed = set(), dict.fromkeys(checks, 0), {k: [] for k in checks}
    bad_input = 0
    for case_id, raw in load(args.outputs):
        if case_id not in EXPECTED or case_id in seen:
            print(f"{case_id} FAIL unknown or duplicate case")
            bad_input += 1
            continue
        seen.add(case_id)
        try:
            out = json.loads(raw)
            assert isinstance(out, dict) and set(out) == {"service", "leave_by", "sentence"}
        except (ValueError, AssertionError):
            print(f"{case_id} FAIL invalid JSON or wrong fields")
            bad_input += 1
            for k in checks:
                failed[k].append(case_id)
            continue
        result = check(case_id, out, args.rule)
        for k, why in result.items():
            if why:
                failed[k].append(case_id)
            else:
                passed[k] += 1
        problems = "; ".join(f"{k}: {why}" for k, why in result.items() if why)
        print(f"{case_id} {'FAIL ' + problems if problems else 'PASS'}")

    missing = sorted(EXPECTED.keys() - seen)
    print(f"\nNo-promise rule: {args.rule}")
    for k in checks:
        print(f"{k:<11} {passed[k]:>2} / {len(EXPECTED)}   failed: {', '.join(failed[k]) or 'none'}")
    if missing:
        print("Missing cases:", ", ".join(missing))
    return int(bool(bad_input or missing or any(failed.values())))


if __name__ == "__main__":
    sys.exit(main())
