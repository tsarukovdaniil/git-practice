import subprocess
import sys
import unittest


class SalesTests(unittest.TestCase):
    def run_sales(self, *amounts):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "main.py", *amounts],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        return result.stdout.splitlines()

    def test_total_and_average(self):
        self.assertEqual(
            self.run_sales("120", "80", "100"),
            ["Сумма: 300 руб.", "Средняя продажа: 100.00 руб."],
        )

    def test_empty_input(self):
        self.assertEqual(
            self.run_sales(),
            ["Сумма: 0 руб.", "Средняя продажа: нет данных"],
        )
