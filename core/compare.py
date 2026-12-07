def similarity(fp_a, fp_b):
    hashes_a = set(item["hash"] for item in fp_a)
    hashes_b = set(item["hash"] for item in fp_b)
    smaller = min(len(hashes_a), len(hashes_b))
    if smaller == 0:
        return 0.0
    return len(hashes_a & hashes_b) / smaller


def _merge(ranges):
    merged = []
    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [(s, e) for s, e in merged]


def matched_regions(fp_a, fp_b):
    common = set(item["hash"] for item in fp_a) & set(item["hash"] for item in fp_b)
    ranges_a = [(i["start_line"], i["end_line"]) for i in fp_a if i["hash"] in common]
    ranges_b = [(i["start_line"], i["end_line"]) for i in fp_b if i["hash"] in common]
    return {"a": _merge(ranges_a), "b": _merge(ranges_b)}
