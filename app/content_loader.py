"""Nạp nội dung khóa học từ các tệp Python trong thư mục content/.

Nội dung được viết dưới dạng tệp .py (chỉ chứa dữ liệu) để có thể dùng chuỗi thô
r'''...''' cho các đoạn code mà không phải escape. Xem content/FORMAT.md.
"""

import os
import runpy
import sys
import textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

CODE_FIELDS = ("code", "check", "starter", "solution", "setup")
TEXT_FIELDS = ("md", "q", "explain", "statement", "intro", "summary", "recap", "example")

# Chủ đề -> danh sách hàm sinh câu hỏi, cập nhật mỗi lần load_all() chạy.
GENERATORS = {}


def _clean_code(text):
    return textwrap.dedent(text).strip("\n")


def _clean_text(text):
    return textwrap.dedent(text).strip()


def _normalize(node):
    """Bỏ thụt lề và dòng trống thừa do cách viết chuỗi nhiều dòng trong tệp nội dung."""
    if isinstance(node, list):
        for item in node:
            _normalize(item)
    elif isinstance(node, dict):
        for key, value in node.items():
            if isinstance(value, str):
                if key in CODE_FIELDS:
                    node[key] = _clean_code(value)
                    if key in ("starter", "solution"):
                        node[key] += "\n"
                elif key in TEXT_FIELDS:
                    node[key] = _clean_text(value)
            elif key in ("pitfalls", "hints") and isinstance(value, list):
                node[key] = [_clean_text(v) if isinstance(v, str) else v for v in value]
            else:
                _normalize(value)
    return node


def _load_var(path, name):
    if not os.path.exists(path):
        return None
    return runpy.run_path(path).get(name)


def day_path(day):
    return os.path.join(CONTENT, "days", "day%02d.py" % day)


def load_day(day):
    """Nội dung một ngày học (dict) hoặc None nếu chưa có tệp."""
    data = _load_var(day_path(day), "DAY")
    return _normalize(data) if data else None


def checks_path(day):
    return os.path.join(CONTENT, "checks", "day%02d.py" % day)


def load_checks(day):
    """Câu kiểm tra nhanh sau từng mục lý thuyết của một ngày (list SECTIONS) hoặc None."""
    data = _load_var(checks_path(day), "SECTIONS")
    return _normalize(data) if data else None


def attach_checks(theory, checks):
    """Gắn `ask` (câu kiểm tra nhanh) và `gen` (mẫu sinh câu) vào mục lý thuyết cùng vị trí, cùng tiêu đề."""
    for sec, extra in zip(theory, checks or []):
        if isinstance(extra, dict) and extra.get("h") == sec.get("h"):
            sec["ask"] = list(extra.get("ask", []))
            sec["gen"] = list(extra.get("gen", []))


def bank_path(topic):
    return os.path.join(CONTENT, "bank", "%s.py" % topic)


def load_bank(topic):
    """Ngân hàng luyện tập của một chủ đề: (dict BANK đã chuẩn hoá, danh sách hàm sinh) hoặc (None, [])."""
    path = bank_path(topic)
    if not os.path.exists(path):
        return None, []
    # Tệp ngân hàng được `from genlib import run, options`, nên thư mục app/ phải nằm trong sys.path.
    app_dir = os.path.dirname(os.path.abspath(__file__))
    if app_dir not in sys.path:
        sys.path.insert(0, app_dir)
    module = runpy.run_path(path)
    bank = module.get("BANK")
    gens = [fn for fn in module.get("GENERATORS", []) if callable(fn)]
    return (_normalize(bank) if bank else None), gens


RONG_DIR = os.path.join(CONTENT, "rong")


def rong_files():
    """Các tệp bài của bộ "Bí kíp luyện rồng" (content/rong/rNN.py), theo thứ tự trong sách."""
    if not os.path.isdir(RONG_DIR):
        return []
    return sorted(os.path.join(RONG_DIR, f) for f in os.listdir(RONG_DIR)
                  if f.startswith("r") and f.endswith(".py") and f[1:-3].isdigit())


def load_rong_file(path):
    data = _load_var(path, "PROBLEMS")
    return _normalize(data) if data else []


def load_rong():
    """Bộ bài "Bí kíp luyện rồng": thông tin các phần và toàn bộ bài, đã gắn tên tệp nguồn."""
    meta = runpy.run_path(os.path.join(RONG_DIR, "parts.py")) if os.path.isdir(RONG_DIR) else {}
    problems = []
    for path in rong_files():
        for ex in load_rong_file(path):
            ex["src"] = os.path.basename(path)[:-3]
            problems.append(ex)
    return dict(source=_normalize(dict(meta.get("SOURCE", {}))), parts=_normalize(list(meta.get("PARTS", []))),
                problems=problems)


def load_all():
    """Toàn bộ nội dung, đã ghép khung lộ trình với nội dung từng ngày."""
    cur = runpy.run_path(os.path.join(CONTENT, "curriculum.py"))
    days = []
    for meta in cur["DAYS"]:
        entry = dict(meta)
        if meta["type"] == "lesson":
            body = load_day(meta["day"])
            if body:
                for key in ("theory", "pitfalls", "quiz", "exercises"):
                    entry[key] = body.get(key, [])
                attach_checks(entry["theory"], load_checks(meta["day"]))
            else:
                entry["missing"] = True
        days.append(entry)

    mocks = _normalize(_load_var(os.path.join(CONTENT, "mocks.py"), "MOCKS") or {})
    reserve = _normalize(_load_var(os.path.join(CONTENT, "reserve.py"), "RESERVE") or [])

    banks, generators = {}, {}
    for topic in cur["TOPICS"]:
        bank, gens = load_bank(topic["id"])
        if bank:
            banks[topic["id"]] = dict(
                recap=bank.get("recap", ""), examples=bank.get("examples", []),
                questions=bank.get("questions", []), exercises=bank.get("exercises", []),
                generators=len(gens),
            )
        if gens:
            generators[topic["id"]] = gens
    GENERATORS.clear()
    GENERATORS.update(generators)

    return dict(
        course=cur["COURSE"], lectures=cur["LECTURES"], topics=cur["TOPICS"],
        phases=cur["PHASES"], days=days, mocks=mocks, reserve=reserve, bank=banks,
        final=cur["FINAL_BLUEPRINT"], resources=cur["RESOURCES"], rong=load_rong(),
    )


def index_exercises(content):
    """id bài tập -> dict bài tập (từ các ngày học và các đề thi thử)."""
    index = {}
    for day in content["days"]:
        for ex in day.get("exercises", []):
            index[ex["id"]] = ex
    for mock in content["mocks"].values():
        for ex in mock.get("exercises", []):
            index[ex["id"]] = ex
    for bank in content.get("bank", {}).values():
        for ex in bank.get("exercises", []):
            index[ex["id"]] = ex
    for ex in content.get("rong", {}).get("problems", []):
        index[ex["id"]] = ex
    return index


def content_mtime():
    """Thời điểm sửa đổi mới nhất của thư mục nội dung, để biết khi nào cần nạp lại."""
    latest = 0.0
    for base, _dirs, files in os.walk(CONTENT):
        for name in files:
            if name.endswith(".py"):
                latest = max(latest, os.path.getmtime(os.path.join(base, name)))
    return latest
