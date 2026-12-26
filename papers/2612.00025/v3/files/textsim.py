"""断片どうしの文字・語の重なり。候補を拾うだけで、同じ文かどうかは決めない。"""
import re, unicodedata

def norm_words(s):
    s = unicodedata.normalize("NFKC", s).lower()
    s = re.sub(r"(\w)[-¬]\s+(\w)", r"\1\2", s)      # 行末ハイフン
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    s = re.sub(r"'", "", s)
    return s.split()

def longest_run(a, b):
    """語の連続一致の最長（語数）と、その語列"""
    best, end = 0, 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best, end = cur[j], i
        prev = cur
    return best, a[end - best:end]

def grams(words, n=5):
    s = " ".join(words)
    return {s[i:i + n] for i in range(max(1, len(s) - n + 1))}

def containment(a, b):
    ga, gb = grams(a), grams(b)
    return len(ga & gb) / max(1, min(len(ga), len(gb)))
