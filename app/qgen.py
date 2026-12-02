"""Sinh câu hỏi trắc nghiệm có số liệu ngẫu nhiên từ các hàm GENERATORS của từng chủ đề."""

import random

REQUIRED = ("q", "options", "answer", "explain")


def build(topic, fn, seed):
    """Một câu hỏi từ hàm sinh `fn` với hạt giống `seed` (cùng seed luôn cho cùng câu hỏi)."""
    q = dict(fn(random.Random(seed)))
    for key in REQUIRED:
        if key not in q:
            raise ValueError("hàm sinh %s thiếu trường %r" % (fn.__name__, key))
    q.setdefault("type", "output" if q.get("code") else "concept")
    q.setdefault("level", 2)
    q.setdefault("mono", bool(q.get("code")) and q["type"] == "output")
    q["topic"] = topic
    q["generated"] = True
    q["template"] = fn.__name__
    q["id"] = "g-%s-%s-%d" % (topic, fn.__name__, seed)
    return q


def generate(generators, topic, count, seed, only=None):
    """`count` câu hỏi cho `topic`, luân phiên các mẫu, không lặp lại trong cùng một lượt.

    `only`: chỉ dùng các mẫu có tên trong danh sách này (câu kiểm tra nhanh của một mục lý thuyết).
    """
    fns = [fn for fn in generators.get(topic, []) if not only or fn.__name__ in only]
    if not fns or count <= 0:
        return []
    rng = random.Random("%s|%s" % (topic, seed))
    rng.shuffle(fns)
    out, seen = [], set()
    attempts = 0
    while len(out) < count and attempts < count * 8:
        fn = fns[attempts % len(fns)]
        attempts += 1
        try:
            q = build(topic, fn, rng.randrange(10 ** 9))
        except Exception:  # noqa: BLE001 - một mẫu hỏng không được làm hỏng cả lượt luyện
            continue
        key = (q["q"], q.get("code", ""))
        if key in seen:
            continue
        seen.add(key)
        out.append(q)
    out.sort(key=lambda item: item["level"])
    return out
