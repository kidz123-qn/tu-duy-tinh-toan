"""Kiểm thử bộ chạy và chấm code: python tools/test_grader.py

Bộ kiểm tra nội dung (validate.py) đã chứng minh lời giải đúng thì được chấm đạt.
Tệp này kiểm tra chiều ngược lại: bài sai, bài lỗi, bài lặp vô hạn phải bị bắt đúng cách.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "app"))

import grader  # noqa: E402

FUNC = dict(id="t-func", mode="function", tests=[
    dict(call="cong(1, 2)", expect="3"),
    dict(call="cong(0.1, 0.2)", expect="0.3"),
    dict(setup="a = [1]", call="them(a, 2)", after="a", expect="[1, 2]"),
    dict(call="chia(1, 0)", raises="ZeroDivisionError"),
    dict(call="chao('An')", stdout="Xin chào An\n"),
])
GOOD = '''
def cong(a, b):
    return a + b

def them(ds, x):
    ds.append(x)

def chia(a, b):
    return a / b

def chao(ten):
    print("Xin chào", ten)
'''

STDIN = dict(id="t-stdin", mode="stdin", tests=[
    dict(stdin="3 4\n", stdout="7\n"),
    dict(stdin="-1 1\n", stdout="0\n"),
])


class GradeFunction(unittest.TestCase):
    def test_correct_solution_passes(self):
        res = grader.grade(FUNC, GOOD)
        self.assertTrue(res["ok"], res)
        self.assertEqual(res["passed"], 5)

    def test_wrong_value_reports_expected_and_got(self):
        res = grader.grade(FUNC, GOOD.replace("return a + b", "return a - b"))
        self.assertFalse(res["ok"])
        first = res["results"][0]
        self.assertEqual((first["expect"], first["got"]), ("3", "-1"))

    def test_print_instead_of_return_gets_a_hint(self):
        res = grader.grade(FUNC, GOOD.replace("return a + b", "print(a + b)"))
        self.assertIn("return", res["results"][0]["msg"])

    def test_true_is_not_one_and_list_is_not_tuple(self):
        ex = dict(mode="function", tests=[dict(call="f()", expect="True"), dict(call="g()", expect="[1, 2]")])
        res = grader.grade(ex, "def f():\n    return 1\n\ndef g():\n    return (1, 2)\n")
        self.assertEqual(res["passed"], 0)

    def test_syntax_error_is_fatal_with_line_number(self):
        res = grader.grade(FUNC, "def cong(a, b)\n    return a + b\n")
        self.assertIn("SyntaxError", res["fatal"])
        self.assertIn("Dòng 1", res["fatal"])
        self.assertEqual(res["passed"], 0)

    def test_runtime_error_only_fails_that_test(self):
        res = grader.grade(FUNC, GOOD.replace("ds.append(x)", "ds.them(x)"))
        self.assertEqual(res["passed"], 4)
        self.assertIn("AttributeError", res["results"][2]["err"])

    def test_missing_exception_is_reported(self):
        res = grader.grade(FUNC, GOOD.replace("return a / b", "return 0"))
        self.assertFalse(res["results"][3]["ok"])

    def test_infinite_loop_times_out(self):
        res = grader.grade(FUNC, "def cong(a, b):\n    while True:\n        pass\n", timeout=1.5)
        self.assertTrue(res["timeout"])
        self.assertEqual(res["passed"], 0)

    def test_top_level_input_is_explained(self):
        res = grader.grade(FUNC, "n = input()\n" + GOOD)
        self.assertIn("input()", res["fatal"])


class GradeStdin(unittest.TestCase):
    def test_correct_program_passes(self):
        res = grader.grade(STDIN, "a, b = input().split()\nprint(int(a) + int(b))\n")
        self.assertTrue(res["ok"], res)

    def test_trailing_spaces_and_blank_lines_are_ignored(self):
        res = grader.grade(STDIN, "a, b = input().split()\nprint(int(a) + int(b), '')\nprint()\n")
        self.assertTrue(res["ok"], res)

    def test_prompt_in_input_fails(self):
        res = grader.grade(STDIN, "a, b = input('Nhập: ').split()\nprint(int(a) + int(b))\n")
        self.assertFalse(res["ok"])

    def test_reading_too_many_lines_is_explained(self):
        res = grader.grade(STDIN, "a = input()\nb = input()\n")
        self.assertIn("EOFError", res["results"][0]["err"])


class RunCode(unittest.TestCase):
    def test_stdin_and_unicode_output(self):
        res = grader.run_code("ten = input()\nprint('Xin chào', ten)\n", "Quang\n")
        self.assertEqual(res["stdout"], "Xin chào Quang\n")
        self.assertTrue(res["ok"])

    def test_traceback_keeps_only_user_frames(self):
        res = grader.run_code("def f(x):\n    return x + 1\nprint(f('a'))\n")
        self.assertIn("TypeError", res["stderr"])
        self.assertIn("Dòng 2, trong f", res["stderr"])
        self.assertNotIn("_runner", res["stderr"])

    def test_runaway_output_is_cut_off(self):
        res = grader.run_code("while True:\n    print('x' * 50)\n")
        self.assertLessEqual(len(res["stdout"]), 21000)
        self.assertIn("in ra quá nhiều", res["stderr"])

    def test_silent_infinite_loop_times_out(self):
        res = grader.run_code("while True:\n    pass\n", timeout=1.0)
        self.assertTrue(res["timeout"])

    @unittest.skipUnless(os.name == "nt", "giới hạn bộ nhớ hiện chỉ cài cho Windows")
    def test_memory_hog_is_stopped_by_the_cap(self):
        # Không có trần bộ nhớ, đoạn này xin khoảng 4 GB và có thể làm treo máy đang thiếu RAM.
        res = grader.run_code("ds = []\nwhile True:\n    ds.append(bytearray(32 * 1024 * 1024))\n")
        self.assertFalse(res["ok"])
        self.assertFalse(res["timeout"], "phải bị chặn bởi trần bộ nhớ, không phải chờ hết giờ")
        self.assertIn("bộ nhớ", res["stderr"])

    def test_normal_program_fits_under_the_cap(self):
        res = grader.run_code("ds = [i * i for i in range(200000)]\nprint(len(ds))\n")
        self.assertEqual(res["stdout"], "200000\n")

    def test_files_written_stay_in_temp_dir(self):
        grader.run_code("open('rac.txt', 'w').write('x')\n")
        self.assertFalse(os.path.exists(os.path.join(ROOT, "rac.txt")))
        self.assertFalse(os.path.exists("rac.txt"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
