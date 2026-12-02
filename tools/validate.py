"""Kiểm tra nội dung khóa học: cấu trúc, đáp án trắc nghiệm, lời giải bài lập trình.

    python tools/validate.py              kiểm tra tất cả
    python tools/validate.py 1 2 3        chỉ kiểm tra các ngày 1, 2, 3
    python tools/validate.py mocks reserve
    python tools/validate.py bank         mọi ngân hàng luyện tập theo chủ đề
    python tools/validate.py bank:loop    chỉ ngân hàng của chủ đề loop
    python tools/validate.py rong         bộ "Bí kíp luyện rồng" (content/rong/)
    python tools/validate.py rong:r03     chỉ tệp content/rong/r03.py

Mỗi câu trắc nghiệm có `verify` hoặc `check` sẽ được chạy thật để đối chiếu đáp án.
Mỗi bài lập trình: lời giải mẫu phải qua mọi ca thử, code khởi đầu thì không.
Thoát với mã 1 nếu có lỗi.
"""

import os
import re
import sys
import threading
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "app"))

import content_loader  # noqa: E402
import grader  # noqa: E402
import qgen  # noqa: E402

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

EMPTY_OUT = "(không in gì)"
QUIZ_TYPES = {"output", "concept", "bug", "fill"}
MIN_QUIZ, MIN_EX = 12, 3
MIN_BY_DAY = {26: (14, 2)}

errors, warnings = [], []


def err(where, msg):
    errors.append("%s: %s" % (where, msg))


def warn(where, msg):
    warnings.append("%s: %s" % (where, msg))


def norm(text):
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def check_quiz_static(q, where, topic_ids, seen_ids, prefix):
    qid = q.get("id", "?")
    where = "%s %s" % (where, qid)
    if not re.fullmatch(prefix + r"\d\d", str(qid)):
        err(where, "id phải có dạng %sNN" % prefix.replace("\\", ""))
    if qid in seen_ids:
        err(where, "id bị trùng")
    seen_ids.add(qid)
    if q.get("topic") not in topic_ids:
        err(where, "topic không hợp lệ: %r" % q.get("topic"))
    if q.get("type") not in QUIZ_TYPES:
        err(where, "type phải thuộc %s" % sorted(QUIZ_TYPES))
    if not q.get("q"):
        err(where, "thiếu câu hỏi q")
    opts = q.get("options")
    if not isinstance(opts, list) or not 4 <= len(opts) <= 5:
        err(where, "options phải có 4 hoặc 5 phương án")
        return
    if not all(isinstance(o, str) and o.strip() for o in opts):
        err(where, "mọi phương án phải là chuỗi không rỗng")
    if len({norm(o) for o in opts}) != len(opts):
        err(where, "có phương án trùng nhau")
    ans = q.get("answer")
    if not isinstance(ans, int) or isinstance(ans, bool) or not 0 <= ans < len(opts):
        err(where, "answer phải là chỉ số (từ 0) của phương án đúng")
    if not q.get("explain"):
        err(where, "thiếu explain")
    for o in opts:
        low = o.lower()
        if "tất cả" in low and ("đáp án" in low or "phương án" in low) or re.search(r"\bcả [a-e] và [a-e]\b", low):
            err(where, "không dùng phương án kiểu 'tất cả đáp án trên' / 'cả A và B' (thứ tự bị xáo trộn)")
    verify, check = q.get("verify"), q.get("check")
    if q.get("type") == "output" and not (verify or check):
        err(where, "câu type='output' phải có verify hoặc check để máy đối chiếu đáp án")
    if verify and not q.get("code"):
        err(where, "có verify nhưng thiếu code")
    if verify and not (verify == "stdout" or re.fullmatch(r"error:\w+", verify)):
        err(where, "verify phải là 'stdout' hoặc 'error:TênNgoạiLệ'")


def check_quiz_run(q, where):
    """Chạy code của câu hỏi và đối chiếu với phương án đúng."""
    where = "%s %s" % (where, q.get("id"))
    opts, ans = q.get("options"), q.get("answer")
    if not isinstance(opts, list) or not isinstance(ans, int) or not 0 <= ans < len(opts):
        return
    verify, check = q.get("verify"), q.get("check")
    stdin = q.get("stdin", "")
    if q.get("code") and not verify and q.get("type") != "fill":
        # Dù không đối chiếu đáp án, code hiển thị vẫn phải đúng cú pháp.
        try:
            compile(q["code"], "<quiz>", "exec")
        except SyntaxError as exc:
            if not q.get("allow_syntax_error"):
                err(where, "code không đúng cú pháp: %s (thêm allow_syntax_error=True nếu cố ý)" % exc.msg)
    if verify:
        res = grader.run_code(q["code"], stdin)
        if verify == "stdout":
            if not res["ok"]:
                err(where, "code chạy lỗi: %s" % res["stderr"][-300:])
                return
            got = norm(res["stdout"]) or EMPTY_OUT
            if got != norm(opts[ans]):
                err(where, "đáp án ghi %r nhưng code in ra %r" % (opts[ans], got))
            wrong = [o for i, o in enumerate(opts) if i != ans and norm(o) == got]
            if wrong:
                err(where, "phương án nhiễu trùng với output thật")
        else:
            name = verify.split(":", 1)[1]
            lines = [ln.strip() for ln in res["stderr"].split("\n") if ln.strip()]
            if res["ok"]:
                err(where, "mong đợi lỗi %s nhưng code chạy bình thường, in ra %r" % (name, res["stdout"][:200]))
            elif not any(re.match(re.escape(name) + r"\b", ln) for ln in lines):
                err(where, "mong đợi lỗi %s nhưng nhận được: %s" % (name, " | ".join(lines[-2:])))
            if name not in opts[ans]:
                err(where, "phương án đúng phải nhắc tới %s" % name)
    if check:
        res = grader.run_code(check, stdin)
        if not res["ok"]:
            err(where, "check chạy lỗi: %s" % res["stderr"][-300:])
            return
        got = norm(res["stdout"]) or EMPTY_OUT
        if got != norm(opts[ans]):
            err(where, "đáp án ghi %r nhưng check in ra %r" % (opts[ans], got))


def check_exercise_static(ex, where, topic_ids, seen_ids, prefix, guided=False):
    eid = ex.get("id", "?")
    where = "%s %s" % (where, eid)
    if guided:
        # Bài luyện tập đi theo trình tự: nhắc lại lý thuyết -> ví dụ mẫu -> đề bài.
        if len(ex.get("recap") or "") < 60:
            err(where, "thiếu recap (nhắc lại lý thuyết, ít nhất vài câu)")
        if "```" not in (ex.get("example") or ""):
            err(where, "thiếu example (ví dụ mẫu có kèm khối code lời giải)")
        elif ex.get("solution") and ex["solution"].strip() in ex["example"]:
            err(where, "example không được chứa nguyên lời giải của chính bài này")
    if not re.fullmatch(prefix + r"\d\d", str(eid)):
        err(where, "id phải có dạng %sNN" % prefix.replace("\\", ""))
    if eid in seen_ids:
        err(where, "id bị trùng")
    seen_ids.add(eid)
    if ex.get("topic") not in topic_ids:
        err(where, "topic không hợp lệ: %r" % ex.get("topic"))
    if ex.get("level") not in (1, 2, 3):
        err(where, "level phải là 1, 2 hoặc 3")
    if ex.get("mode") not in ("function", "stdin"):
        err(where, "mode phải là 'function' hoặc 'stdin'")
    for key in ("title", "statement", "starter", "solution"):
        if not ex.get(key):
            err(where, "thiếu %s" % key)
    if not ex.get("hints"):
        err(where, "cần ít nhất 1 gợi ý trong hints")
    tests = ex.get("tests")
    if not isinstance(tests, list) or len(tests) < 4:
        err(where, "cần ít nhất 4 ca thử")
        return
    for i, t in enumerate(tests):
        if ex.get("mode") == "stdin":
            if "stdout" not in t:
                err(where, "ca thử %d (stdin) phải có stdout" % (i + 1))
        else:
            if not (t.get("call") or t.get("after")):
                err(where, "ca thử %d phải có call hoặc after" % (i + 1))
            if not ({"expect", "stdout", "raises"} & set(t)):
                err(where, "ca thử %d phải có expect, stdout hoặc raises" % (i + 1))


def check_exercise_run(ex, where):
    where = "%s %s" % (where, ex.get("id"))
    if not ex.get("solution") or not isinstance(ex.get("tests"), list):
        return
    res = grader.grade(ex, ex["solution"])
    if not res["ok"]:
        if res.get("fatal"):
            err(where, "lời giải mẫu lỗi: %s" % res["fatal"])
        for r in res["results"]:
            if not r.get("ok"):
                detail = r.get("err") or r.get("msg") or ""
                err(where, "lời giải mẫu trượt ca %d [%s]: mong đợi %s, nhận %s %s" % (
                    r["i"] + 1, r["label"].replace("\n", " ; ")[:80],
                    r.get("expect", r.get("out_expect")), r.get("got", r.get("out")), detail))
    if ex.get("starter"):
        try:
            compile(ex["starter"], "<starter>", "exec")
        except SyntaxError as exc:
            err(where, "starter không đúng cú pháp: %s" % exc.msg)
            return
        res = grader.grade(ex, ex["starter"])
        if res["ok"]:
            err(where, "starter đã qua hết ca thử (bài không còn gì để làm)")


def collect(targets):
    content = content_loader.load_all()
    topic_ids = {t["id"] for t in content["topics"]}
    seen = set()
    jobs = []

    want_all = not targets
    want_days = {int(t) for t in targets if t.isdigit()}

    for day in content["days"]:
        n = day["day"]
        if day["type"] != "lesson" or not (want_all or n in want_days):
            continue
        where = "Ngày %d" % n
        if day.get("missing"):
            (err if n in want_days else warn)(where, "chưa có tệp content/days/day%02d.py" % n)
            continue
        min_q, min_e = MIN_BY_DAY.get(n, (MIN_QUIZ, MIN_EX))
        if len(day["quiz"]) < min_q:
            err(where, "cần ít nhất %d câu trắc nghiệm, hiện có %d" % (min_q, len(day["quiz"])))
        if len(day["exercises"]) < min_e:
            err(where, "cần ít nhất %d bài lập trình, hiện có %d" % (min_e, len(day["exercises"])))
        if len(day.get("theory", [])) < 3:
            err(where, "cần ít nhất 3 mục lý thuyết")
        for sec in day.get("theory", []):
            if not sec.get("h") or not sec.get("md"):
                err(where, "mỗi mục lý thuyết cần h và md")
        if len(day.get("pitfalls", [])) < 3:
            err(where, "cần ít nhất 3 bẫy thường gặp")
        checks = content_loader.load_checks(n)
        if checks is None:
            err(where, "chưa có content/checks/day%02d.py (câu kiểm tra nhanh sau từng mục lý thuyết)" % n)
        else:
            check_sections(n, day, checks, where, topic_ids, seen, jobs)
        for q in day["quiz"]:
            check_quiz_static(q, where, topic_ids, seen, r"d%02d-q" % n)
            if q.get("topic") in topic_ids and q["topic"] not in day["topics"] and n != 12:
                warn(where + " " + q.get("id", "?"), "topic %r khác chủ đề của ngày %s" % (q["topic"], day["topics"]))
            jobs.append((check_quiz_run, q, where))
        for ex in day["exercises"]:
            check_exercise_static(ex, where, topic_ids, seen, r"d%02d-e" % n, guided=True)
            jobs.append((check_exercise_run, ex, where))

    if want_all or "mocks" in targets:
        if not content["mocks"]:
            (err if "mocks" in targets else warn)("Thi thử", "chưa có content/mocks.py")
        for mid, mock in content["mocks"].items():
            where = "Đề %s" % mid
            if not mock.get("title") or not mock.get("minutes"):
                err(where, "thiếu title hoặc minutes")
            if len(mock.get("exercises", [])) < 4:
                err(where, "cần ít nhất 4 bài")
            for ex in mock.get("exercises", []):
                check_exercise_static(ex, where, topic_ids, seen, r"%s-e" % re.escape(mid))
                jobs.append((check_exercise_run, ex, where))

    if want_all or "reserve" in targets:
        if not content["reserve"]:
            (err if "reserve" in targets else warn)("Ngân hàng dự trữ", "chưa có content/reserve.py")
        per_topic = {}
        for q in content["reserve"]:
            check_quiz_static(q, "Dự trữ", topic_ids, seen, r"rv-%s-" % re.escape(str(q.get("topic"))))
            per_topic[q.get("topic")] = per_topic.get(q.get("topic"), 0) + 1
            jobs.append((check_quiz_run, q, "Dự trữ"))
        if content["reserve"]:
            for tid in sorted(topic_ids):
                if per_topic.get(tid, 0) < 3:
                    err("Dự trữ", "chủ đề %s cần ít nhất 3 câu, hiện có %d" % (tid, per_topic.get(tid, 0)))

    if want_all or want_days:
        check_ask_duplicates(content, want_days)

    bank_targets = {t.split(":", 1)[1] for t in targets if t.startswith("bank:")}
    want_bank = want_all or "bank" in targets or bank_targets
    if want_bank:
        for topic in content["topics"]:
            tid = topic["id"]
            if bank_targets and tid not in bank_targets:
                continue
            bank = content["bank"].get(tid)
            where = "Ngân hàng %s" % tid
            if not bank:
                (err if (tid in bank_targets or "bank" in targets) else warn)(where, "chưa có content/bank/%s.py" % tid)
                continue
            check_bank(tid, bank, where, topic_ids, seen, jobs)
        check_duplicates(content, bank_targets)

    rong_targets = {t.split(":", 1)[1] for t in targets if t.startswith("rong:")}
    if want_all or "rong" in targets or rong_targets:
        check_rong(content, rong_targets, topic_ids, jobs)

    return content, jobs


# ---- Bộ bài "Bí kíp luyện rồng" (content/rong/) ------------------------------

MIN_RONG_TESTS = 5


def check_rong(content, only_files, topic_ids, jobs):
    rong = content.get("rong") or {}
    parts = {p.get("id") for p in rong.get("parts", [])}
    if not parts:
        err("Luyện rồng", "thiếu PARTS trong content/rong/parts.py")
    if only_files:
        known = {ex.get("src") for ex in rong.get("problems", [])}
        for name in sorted(only_files - known):
            err("Luyện rồng", "không có bài nào trong content/rong/%s.py (thiếu tệp hoặc PROBLEMS rỗng)" % name)
    owner = {}
    last = {}
    for ex in rong.get("problems", []):
        src = ex.get("src", "?")
        eid = ex.get("id", "?")
        where = "Luyện rồng %s %s" % (src, eid)
        mine = not only_files or src in only_files
        if eid in owner:
            if mine or owner[eid] in only_files:
                err(where, "id bị trùng (đã có trong %s)" % owner[eid])
            continue
        owner[eid] = src
        if not mine:
            continue
        m = re.fullmatch(r"lr-(\d{3})", str(eid))
        if not m:
            err(where, "id phải có dạng lr-NNN (NNN là số thứ tự bài trong sách)")
        elif ex.get("num") != int(m.group(1)):
            err(where, "num phải bằng số trong id (%s)" % int(m.group(1)))
        if isinstance(ex.get("num"), int):
            if src in last and ex["num"] <= last[src]:
                warn(where, "bài không xếp theo thứ tự tăng dần của số bài trong sách")
            last[src] = ex["num"]
        if ex.get("part") not in parts:
            err(where, "part phải là một trong %s" % sorted(parts))
        if ex.get("topic") not in topic_ids:
            err(where, "topic không hợp lệ: %r" % ex.get("topic"))
        if ex.get("level") not in (1, 2, 3):
            err(where, "level phải là 1, 2 hoặc 3")
        if ex.get("mode") != "stdin":
            err(where, "mode phải là 'stdin' (đọc input, in output như đề gốc)")
        for key in ("title", "statement", "starter", "solution"):
            if not ex.get(key):
                err(where, "thiếu %s" % key)
        hints = ex.get("hints")
        if not isinstance(hints, list) or len(hints) < 2:
            err(where, "hints (hướng tư duy) cần ít nhất 2 bước")
        if len(ex.get("explain") or "") < 60:
            err(where, "thiếu explain (phân tích đáp án, ít nhất vài câu)")
        tests = ex.get("tests")
        if not isinstance(tests, list) or len(tests) < MIN_RONG_TESTS:
            err(where, "cần ít nhất %d ca thử" % MIN_RONG_TESTS)
            continue
        samples = ex.get("samples")
        if not isinstance(samples, int) or not 1 <= samples <= len(tests):
            err(where, "samples phải là số ví dụ của sách (1..số ca thử), các ví dụ đặt đầu danh sách tests")
        for i, t in enumerate(tests):
            if not isinstance(t.get("stdin"), str) or not isinstance(t.get("stdout"), str):
                err(where, "ca thử %d phải có stdin và stdout dạng chuỗi" % (i + 1))
        stdins = [t.get("stdin") for t in tests]
        if len(set(stdins)) != len(stdins):
            warn(where, "có ca thử trùng input")
        jobs.append((check_exercise_run, ex, "Luyện rồng %s" % src))


# ---- Câu kiểm tra nhanh sau từng mục lý thuyết (content/checks/dayNN.py) ----

MIN_ASK = 5   # mỗi lần mở chỉ hiện 2–3 câu, nên cần dư để lần sau gặp câu khác


def check_sections(n, day, checks, where, topic_ids, seen, jobs):
    theory = day.get("theory", [])
    if not isinstance(checks, list):
        err(where, "SECTIONS trong content/checks/day%02d.py phải là list" % n)
        return
    if len(checks) != len(theory):
        err(where, "checks có %d mục nhưng lý thuyết có %d mục (phải khớp từng mục, đúng thứ tự)" % (len(checks), len(theory)))
    gen_names = {tid: {fn.__name__ for fn in fns} for tid, fns in content_loader.GENERATORS.items()}
    for i, (sec, chk) in enumerate(zip(theory, checks), 1):
        w = "%s mục %d" % (where, i)
        if chk.get("h") != sec.get("h"):
            err(w, "h phải trùng tiêu đề mục lý thuyết: %r (đang ghi %r)" % (sec.get("h"), chk.get("h")))
        ask = chk.get("ask", [])
        if len(ask) < MIN_ASK:
            err(w, "cần ít nhất %d câu trong ask, hiện có %d" % (MIN_ASK, len(ask)))
        for q in ask:
            check_quiz_static(q, w, topic_ids, seen, r"d%02d-t%d-" % (n, i))
            if q.get("level") not in (1, 2, 3):
                err("%s %s" % (w, q.get("id")), "thiếu level (1 cơ bản, 2 vận dụng, 3 nâng cao)")
            if q.get("topic") in topic_ids and q["topic"] not in day["topics"] and n != 12:
                warn("%s %s" % (w, q.get("id")), "topic %r khác chủ đề của ngày %s" % (q["topic"], day["topics"]))
            jobs.append((check_quiz_run, q, w))
        for spec in chk.get("gen", []):
            tid, _, name = str(spec).partition(".")
            if name not in gen_names.get(tid, set()):
                err(w, "gen %r không tồn tại (dạng 'chủ_đề.tên_hàm', hàm phải có trong GENERATORS của content/bank/<chủ đề>.py)" % spec)


def _qkey(q):
    return (re.sub(r"\s+", " ", q.get("q", "")).strip().lower(), re.sub(r"\s+", " ", q.get("code", "")).strip())


def check_ask_duplicates(content, only_days):
    """Câu kiểm tra nhanh không được trùng nguyên văn với câu đã có ở bất kỳ đâu."""
    seen = {}
    for day in content["days"]:
        for q in day.get("quiz", []):
            seen.setdefault(_qkey(q), q["id"])
    for q in content["reserve"]:
        seen.setdefault(_qkey(q), q["id"])
    for bank in content["bank"].values():
        for q in bank.get("questions", []):
            seen.setdefault(_qkey(q), q.get("id"))
    for day in content["days"]:
        for sec in day.get("theory", []):
            for q in sec.get("ask", []):
                k = _qkey(q)
                if k in seen and (not only_days or day["day"] in only_days):
                    err("Ngày %d %s" % (day["day"], q.get("id")), "trùng nội dung với câu %s" % seen[k])
                seen.setdefault(k, q.get("id"))


# ---- Ngân hàng luyện tập theo chủ đề ---------------------------------------

BANK_MIN = dict(questions=45, concept=20, per_level=8, examples=3, exercises=3, generators=4)
BANK_OVERRIDE = {
    "ct": dict(questions=36, concept=36, per_level=6, exercises=0, generators=0),
    "file": dict(generators=2),
    "lib": dict(generators=2),
}
GEN_SEEDS = 40        # số hạt giống thử cho mỗi hàm sinh
GEN_REAL_RUNS = 5     # số câu của mỗi hàm sinh được chạy lại trong tiến trình riêng để đối chiếu


def check_bank(tid, bank, where, topic_ids, seen, jobs):
    need = dict(BANK_MIN, **BANK_OVERRIDE.get(tid, {}))
    if len(bank.get("recap") or "") < 400:
        err(where, "recap quá ngắn: cần bản tóm tắt lý thuyết của cả chủ đề")
    examples = bank.get("examples", [])
    if len(examples) < need["examples"]:
        err(where, "cần ít nhất %d ví dụ mẫu, hiện có %d" % (need["examples"], len(examples)))
    for item in examples:
        if not item.get("title") or len(item.get("md") or "") < 120:
            err(where, "mỗi ví dụ mẫu cần title và md (đề + lời giải từng bước)")

    questions = bank.get("questions", [])
    if len(questions) < need["questions"]:
        err(where, "cần ít nhất %d câu hỏi, hiện có %d" % (need["questions"], len(questions)))
    concept = sum(1 for q in questions if q.get("type") == "concept")
    if concept < need["concept"]:
        err(where, "cần ít nhất %d câu lý thuyết (type='concept'), hiện có %d" % (need["concept"], concept))
    for level in (1, 2, 3):
        have = sum(1 for q in questions if q.get("level") == level)
        if have < need["per_level"]:
            err(where, "cần ít nhất %d câu mức %d, hiện có %d" % (need["per_level"], level, have))
    for q in questions:
        check_quiz_static(q, where, topic_ids, seen, r"bk-%s-\d" % re.escape(tid))
        if q.get("topic") != tid:
            err("%s %s" % (where, q.get("id")), "topic phải là %r" % tid)
        if q.get("level") not in (1, 2, 3):
            err("%s %s" % (where, q.get("id")), "thiếu level (1 cơ bản, 2 vận dụng, 3 nâng cao)")
        jobs.append((check_quiz_run, q, where))

    exercises = bank.get("exercises", [])
    if len(exercises) < need["exercises"]:
        err(where, "cần ít nhất %d bài lập trình, hiện có %d" % (need["exercises"], len(exercises)))
    if exercises and sorted(e.get("level") for e in exercises)[:3] != [1, 2, 3] and len(exercises) == 3:
        err(where, "ba bài lập trình phải có đủ mức 1, 2, 3")
    for ex in exercises:
        check_exercise_static(ex, where, topic_ids, seen, r"bk-%s-e" % re.escape(tid), guided=True)
        jobs.append((check_exercise_run, ex, where))

    gens = content_loader.GENERATORS.get(tid, [])
    if len(gens) < need["generators"]:
        err(where, "cần ít nhất %d hàm sinh câu hỏi trong GENERATORS, hiện có %d" % (need["generators"], len(gens)))
    for fn in gens:
        jobs.append((check_generator, (tid, fn), where))


def check_generator(spec, where):
    """Chạy một hàm sinh với nhiều hạt giống: câu hỏi phải hợp lệ, đa dạng và đáp án đúng khi chạy thật."""
    tid, fn = spec
    where = "%s hàm sinh %s" % (where, fn.__name__)
    variants, samples = set(), []
    for seed in range(GEN_SEEDS):
        try:
            q = qgen.build(tid, fn, seed)
        except Exception as exc:  # noqa: BLE001
            err(where, "seed %d lỗi: %s: %s" % (seed, type(exc).__name__, exc))
            return
        opts, ans = q.get("options"), q.get("answer")
        if not isinstance(opts, list) or len(opts) != 4 or len({norm(str(o)) for o in opts}) != 4:
            err(where, "seed %d: cần đúng 4 phương án khác nhau, nhận %r" % (seed, opts))
            return
        if not isinstance(ans, int) or not 0 <= ans < 4:
            err(where, "seed %d: answer không hợp lệ" % seed)
            return
        if not q.get("q") or not q.get("explain") or q.get("level") not in (1, 2, 3):
            err(where, "seed %d: thiếu q, explain hoặc level (1–3)" % seed)
            return
        variants.add((q["q"], q.get("code", "")))
        samples.append(q)
    if len(variants) < 8:
        err(where, "chỉ sinh ra %d biến thể khác nhau trong %d seed (cần ít nhất 8)" % (len(variants), GEN_SEEDS))
    # Đối chiếu đáp án bằng cách chạy code trong tiến trình riêng, đúng như máy của người học.
    for q in samples[:GEN_REAL_RUNS]:
        if not q.get("code") or q.get("type") != "output":
            continue
        res = grader.run_code(q["code"], q.get("stdin", ""))
        want = norm(str(q["options"][q["answer"]]))
        if want.startswith("Lỗi "):
            name = want.split()[1]
            if res["ok"] or name not in res["stderr"]:
                err(where, "%s: đáp án ghi %r nhưng code không ném lỗi đó" % (q["id"], want))
        else:
            got = norm(res["stdout"]) or EMPTY_OUT
            if not res["ok"] or got != want:
                err(where, "%s: đáp án ghi %r nhưng code in ra %r %s" % (q["id"], want, got, res["stderr"][-200:]))


def check_duplicates(content, only_topics):
    """Câu của ngân hàng không được trùng với câu đã có (bài hằng ngày, dự trữ, hay chính ngân hàng)."""
    def key(q):
        return (re.sub(r"\s+", " ", q.get("q", "")).strip().lower(), re.sub(r"\s+", " ", q.get("code", "")).strip())

    seen = {}
    for day in content["days"]:
        for q in day.get("quiz", []):
            seen.setdefault(key(q), q["id"])
    for q in content["reserve"]:
        seen.setdefault(key(q), q["id"])
    for tid, bank in content["bank"].items():
        for q in bank.get("questions", []):
            k = key(q)
            if k in seen and (not only_topics or tid in only_topics):
                err("Ngân hàng %s %s" % (tid, q.get("id")), "trùng nội dung với câu %s" % seen[k])
            seen.setdefault(k, q.get("id"))


def main():
    targets = sys.argv[1:]
    content, jobs = collect(targets)
    # Máy chủ chỉ cho 2 bài chạy cùng lúc; khi kiểm tra hàng trăm mục thì nới ra cho nhanh.
    # VALIDATE_WORKERS nhỏ hơn khi chạy nhiều bộ kiểm tra cùng lúc, để không ngốn RAM.
    workers = max(1, int(os.environ.get("VALIDATE_WORKERS", "6") or 6))
    grader.RUN_SLOTS = threading.BoundedSemaphore(workers)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(lambda job: job[0](job[1], job[2]), jobs))

    n_quiz = sum(1 for j in jobs if j[0] is check_quiz_run)
    n_ex = sum(1 for j in jobs if j[0] is check_exercise_run)
    n_gen = sum(1 for j in jobs if j[0] is check_generator)
    print("Đã kiểm tra %d câu trắc nghiệm, %d bài lập trình%s." % (
        n_quiz, n_ex, ", %d hàm sinh câu hỏi" % n_gen if n_gen else ""))
    for w in sorted(warnings):
        print("  [cảnh báo] " + w)
    for e in sorted(errors):
        print("  [LỖI] " + e)
    if errors:
        print("KHÔNG ĐẠT: %d lỗi." % len(errors))
        return 1
    print("ĐẠT." + (" (%d cảnh báo)" % len(warnings) if warnings else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
