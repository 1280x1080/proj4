#!/usr/bin/env python3
"""Score candidate YouTube Shorts titles for how "human" they sound.

Rules and norms come from YTShorts-92K (92,654 real Shorts, 340 creators,
Jan 2025 - Apr 2026). Standard library only.

Usage:
  python3 check_titles.py --topic "Comedy / Entertainment" "title one" "title two" ...
  printf 'title one\ntitle two\n' | python3 check_titles.py --topic Comedy
  python3 check_titles.py --desc "the description text"
Topics: Animals, Animation, Beauty / Fashion, Challenges / Pranks / Family,
Comedy / Entertainment, DIY / Art / Craft, Fitness / Health / Medical,
Food / Cooking, Lifestyle / Vlog, Science / Education, Sports, Tech / Gaming
(a partial name such as "comedy" or "science" is fine).
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NORMS = json.load(open(os.path.join(HERE, "norms.json"), encoding="utf-8"))
EXAMPLES_PATH = os.path.join(HERE, "..", "references", "examples.jsonl")

# Words/phrases that appear in fewer than ~0.1% of 72k real English Shorts titles
# but show up constantly in AI-written titles. (prevalence in real titles)
AI_TELLS = {
    r"\bunveil": "unveil (0.00%)", r"\bdelv": "delve (0.00%)", r"\bembark": "embark (0.00%)",
    r"\btapestr": "tapestry (0.00%)", r"\btestament": "testament (0.00%)", r"\bwhimsic": "whimsical (0.00%)",
    r"\bcaptivat": "captivating (0.00%)", r"\bmesmeriz": "mesmerizing (0.00%)", r"\bbreathtak": "breathtaking (0.00%)",
    r"jaw[- ]?drop": "jaw-dropping (0.00%)", r"\btale of\b": "a tale of (0.00%)", r"\bfascinat": "fascinating (0.00%)",
    r"\bdive into\b": "dive into (0.00%)", r"\bmind[- ]?blow": "mind-blowing (0.01%)", r"\bunleash": "unleash (0.01%)",
    r"ever wondered": "ever wondered (0.01%)", r"\bthe art of\b": "the art of (0.02%)", r"won'?t believe": "you won't believe (0.02%)",
    r"\bexplor": "explore (0.03%)", r"\bthe power of\b": "the power of (0.03%)", r"\bstunning\b": "stunning (0.03%)",
    r"\bsecrets? of\b": "secrets of (0.04%)", r"\bjourney\b": "journey (0.06%)", r"\bunlock": "unlock (0.06%)",
    r"\bdiscover": "discover (0.08%)", r"\bincredible\b": "incredible (0.08%)", r"\bhilarious\b": "hilarious (0.09%)",
    r"\bepic\b": "epic (0.14%)", r"\bamazing\b": "amazing (0.15%)", r"\bultimate\b": "ultimate (0.31%)",
    r"\belevate": "elevate", r"\bseamless": "seamless", r"\bmagical\b": "magical", r"\bunforgettable\b": "unforgettable",
    r"\bextraordinary\b": "extraordinary", r"\bmust[- ]see\b": "must-see", r"\bgame[- ]?changer": "game-changer",
    r"\bhidden gem": "hidden gem", r"\bnext level\b": "next level", r"\blike never before\b": "like never before",
    r"\bcomedy gold\b": "comedy gold", r"\bpure (chaos|gold|genius)\b": "pure chaos/gold/genius",
    r"\bwatch (till|until) the end\b": "watch till the end",
}
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\U0001F000-\U0001F2FF\u2B50\u2764]")
WORD = re.compile(r"[A-Za-z']+")
STOP = set("the and you your for from with this that what when how why who are was his her she they them our its can get got not just out all one into over have has had did does about then than there their here".split())


def pick_topic(name):
    if not name:
        return None
    for t in NORMS:
        if t != "_all" and name.lower() in t.lower():
            return t
    return None


def core(t):
    return re.sub(r"\s+", " ", re.sub(r"#\w+", "", t)).strip()


def check(title, topic):
    n = NORMS.get(topic) or NORMS["_all"]
    c = core(title)
    words = c.split()
    alpha = WORD.findall(c)
    issues, score = [], 100

    for pat, label in AI_TELLS.items():
        if re.search(pat, c, re.I):
            issues.append(f"AI-sounding word: {label}")
            score -= 25
    if re.search(r"\w:\s+\w", c):
        issues.append("'X: Y' colon structure (1.6% of real titles; classic AI pattern)")
        score -= 20
    if "—" in c or ";" in c:
        issues.append("em dash / semicolon (<0.4% of real titles)")
        score -= 15
    if re.match(r"(?i)^(get ready|prepare|join|witness|experience|behold)\b", c):
        issues.append("announcer-style opener (reads like an ad)")
        score -= 15

    wc = len(words)
    if wc < n["p10_words"]:
        issues.append(f"short for this topic ({wc} words; most are {int(n['p10_words'])}-{int(n['p90_words'])})")
        score -= 5
    if wc > n["p90_words"]:
        issues.append(f"too long ({wc} words; 90% of real titles here are <= {int(n['p90_words'])})")
        score -= 15

    long_words = [w for w in alpha if len(w) > 3]
    if len(long_words) >= 5 and all(w[0].isupper() for w in long_words) and n.get("title_case_pct", 30) < 35:
        issues.append(f"Every Word Capitalized (only {n.get('title_case_pct')}% of titles in this topic do this)")
        score -= 10

    if re.search(r"#\w", title):
        issues.append("hashtag in the title: remove it (titles with 1-2 hashtags did ~5-6% worse). If a tag is really needed, it goes in the description")
        score -= 30
    if re.search(r"@\w", title):
        issues.append("@mention in the title: remove it (titles with @ did ~13% worse). Credit goes in the description")
        score -= 30

    emojis = EMOJI.findall(title)
    if len(emojis) > 3:
        issues.append(f"{len(emojis)} emojis (more than 3 looks spammy)")
        score -= 10
    if len(set(emojis)) >= 3:
        issues.append("3+ different emojis (real titles usually use one, sometimes repeated)")
        score -= 5

    if c.count("!") >= 2 or "?!" in c or "!?" in c:
        issues.append("multiple !/?! (did ~7% worse within the same channel)")
        score -= 5
    if re.search(r"(?i)\b(this|these|you|i)\b", c) is None and wc >= 6 and not re.search(r"\d", c) and re.search(r"(?i)\b(the|a|an)\b", c) and c.istitle():
        issues.append("reads like a generic headline; add a person, a number, or a reaction")
        score -= 5

    return max(score, 0), issues


GENERIC_TAGS = {"shorts", "short", "viral", "viralshorts", "viralvideo", "fyp", "foryou", "foryoupage", "trending",
                "trend", "explore", "explorepage", "shortsfeed", "shortsvideo", "subscribe", "like", "youtube",
                "youtubeshorts", "ytshorts", "funny", "funnyvideos", "comedy", "video", "feed", "reels", "tiktok"}


def check_description(desc):
    issues, score = [], 100
    words = re.sub(r"[#@]\w+", "", desc).split()
    tags = re.findall(r"#(\w+)", desc)
    mentions = re.findall(r"@[\w.]+", desc)
    for pat, label in AI_TELLS.items():
        if re.search(pat, desc, re.I):
            issues.append(f"AI-sounding word: {label}")
            score -= 15
    if "—" in desc:
        issues.append("em dash (AI tell)")
        score -= 10
    if len(words) < 10:
        issues.append(f"very short ({len(words)} words). 25-100 words did best (+3-5%); 1-25 words did slightly worse")
        score -= 10
    elif len(words) > 120:
        issues.append(f"long ({len(words)} words). 25-100 is the sweet spot")
        score -= 5
    generic = [t for t in tags if t.lower() in GENERIC_TAGS]
    if generic:
        issues.append("generic hashtags (" + ", ".join("#" + t for t in generic) + "): drop them, they say nothing about the niche")
        score -= 10
    if len(tags) > 5:
        issues.append(f"{len(tags)} hashtags. 3-5 niche-specific tags did best (+8.5%); 6-10 did slightly worse")
        score -= 10
    if mentions:
        issues.append("@ used (" + ", ".join(mentions) + "): keep ONLY if it credits the original creator, a featured person or a collab")
    if re.search(r"(?i)(watch (till|until) the end|smash that like|don'?t forget to (like|subscribe))", desc):
        issues.append("stock YouTuber filler / begging line")
        score -= 10
    return max(score, 0), issues


def nearest(title, topic, k=3):
    try:
        bank = [json.loads(l) for l in open(EXAMPLES_PATH, encoding="utf-8")]
    except OSError:
        return []
    q = set(w.lower() for w in WORD.findall(core(title)) if len(w) > 2) - STOP
    scored = []
    for e in bank:
        s = set(w.lower() for w in WORD.findall(e["title"]) if len(w) > 2) - STOP
        if not q & s:
            continue
        j = len(q & s) / (len(q | s) or 1) + (0.05 if e["topic"] == topic else 0)
        scored.append((j, e))
    scored.sort(key=lambda x: -x[0])
    return [e for j, e in scored[:k]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", default="")
    ap.add_argument("--similar", action="store_true", help="show similar real high-performing titles")
    ap.add_argument("--desc", help="check a description instead of titles")
    ap.add_argument("titles", nargs="*")
    a = ap.parse_args()
    if a.desc is not None:
        score, issues = check_description(a.desc)
        print(f"[{score:3d}] description")
        for i in issues:
            print(f"       - {i}")
        print("\n100 = nothing flagged. Pass mark: 85+.")
        return
    titles = a.titles or [l.strip() for l in sys.stdin if l.strip()]
    topic = pick_topic(a.topic)
    if a.topic and not topic:
        print(f"(unknown topic '{a.topic}', using overall norms)")
    results = sorted(((check(t, topic), t) for t in titles), key=lambda x: -x[0][0])
    for (score, issues), t in results:
        print(f"[{score:3d}] {t}")
        for i in issues:
            print(f"       - {i}")
        if a.similar:
            for e in nearest(t, topic):
                print(f"       ~ real: \"{e['core']}\" ({e['x_channel_avg']}x channel median, {e['topic']})")
    print("\n100 = nothing flagged. Pass mark: 85+. This checks how human it sounds, not whether it fits the clip.")


if __name__ == "__main__":
    main()
