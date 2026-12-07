import hashlib

from core.normalizer import normalize
from core.tokenizer import tokenize


def kgrams(tokens, k):
    result = []
    for i in range(len(tokens) - k + 1):
        group = tokens[i:i + k]
        result.append({
            "text": " ".join(t["text"] for t in group),
            "start_line": group[0]["line"],
            "end_line": group[-1]["line"],
        })
    return result


def hash_kgram(text):
    digest = hashlib.md5(text.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "big")


def winnow(hashes, w):
    n = len(hashes)
    if n == 0:
        return []
    selected = []
    last = -1
    for start in range(max(n - w + 1, 1)):
        end = min(start + w, n)
        min_pos = start
        for i in range(start, end):
            if hashes[i] <= hashes[min_pos]:
                min_pos = i
        if min_pos != last:
            selected.append((min_pos, hashes[min_pos]))
            last = min_pos
    return selected


def fingerprint(source_code, k, w):
    return fingerprint_tokens(normalize(tokenize(source_code)), k, w)


def fingerprint_tokens(tokens, k, w):
    if len(tokens) < k:
        return []
    grams = kgrams(tokens, k)
    hashes = [hash_kgram(g["text"]) for g in grams]
    result = []
    for pos, h in winnow(hashes, w):
        result.append({
            "hash": h,
            "start_line": grams[pos]["start_line"],
            "end_line": grams[pos]["end_line"],
        })
    return result
