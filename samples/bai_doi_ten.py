# Bai lam cua sinh vien B
def read_scores(path):
    result = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            name, score = line.strip().split(",")
            result.append((name, float(score)))
    return result


def average(items):
    """Tinh diem trung binh"""
    total = 0
    for name, score in items:
        total += score
    return total / len(items)


def classify(score):
    # phan loai hoc luc
    if score >= 8.0:
        return "A"
    elif score >= 6.5:
        return "B"
    elif score >= 4:
        return "C"
    return "D"


def summary(items):
    counter = {}
    for name, score in items:
        kind = classify(score)
        counter[kind] = counter.get(kind, 0) + 1
    return counter
