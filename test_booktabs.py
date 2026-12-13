import csv
import unittest
from pathlib import Path

from booktabs import parse, render, tex


class Tables(unittest.TestCase):
    def test_example(self):
        path = Path(__file__).parent / "examples"
        self.assertEqual(render((path / "bench.csv").read_text()), (path / "bench.tex").read_text())

    def test_quoting(self):
        self.assertEqual(parse('\ufeffx,y\r\n"one,\n""two""", 3'), (["x", "y"], [['one, "two"', '3']]))

    def test_tex(self):
        self.assertEqual(tex("A&B_50%"), r"A\&B\_50\%")
        self.assertEqual(tex(r"\end{tabular}"), r"\textbackslash{}end\{tabular\}")
        self.assertIn("{@{}cc@{}}", render("x,y\n1,2", "cc"))

    def test_rejected(self):
        for data in ["", "x,y", "x,x\n1,2", "x,y\n1", "x,\n1,2", 'x,y\n"q,2', "x,y\n0,\0"]:
            with self.assertRaises((csv.Error, ValueError)):
                render(data)
        with self.assertRaises(ValueError):
            render("x,y\n1,2", "l|")

    def test_limit(self):
        with self.assertRaises(ValueError):
            render("x,y\n" + "a,b\n" * 2001)
