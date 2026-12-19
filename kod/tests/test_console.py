"""Konsolun normal giriş noktası üzerinden uçtan uca kullanım testleri."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

import main


CODE_DIR = Path(__file__).resolve().parents[1]


class ConsoleTests(unittest.TestCase):
    def run_console(self, lines: list[str], from_project_root: bool = False) -> str:
        """Gerçek Python giriş noktasını, terminal girdisi vererek çalıştırır."""
        script = "kod/main.py" if from_project_root else "main.py"
        working_dir = CODE_DIR.parent if from_project_root else CODE_DIR
        input_text = "\n".join(lines) + "\n" if lines else ""
        completed = subprocess.run(
            [sys.executable, "-B", script],
            cwd=working_dir,
            input=input_text,
            capture_output=True,
            encoding="utf-8",
            timeout=15,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stderr, "")
        self.assertIn("Program sonlandırıldı.", completed.stdout)
        return completed.stdout

    def test_tables_and_multiple_word_simulations(self):
        output = self.run_console([
            "a|b", "1", "a", "1", "b", "1", "c", "1", "", "1", "ad", "0",
        ])
        headings = (
            "Girilen düzenli ifade: a|b", "Postfix: a b |", "NFA geçiş tablosu",
            "DFA geçiş tablosu", "DFA-NFA durum kümesi eşleştirmeleri",
            "Minimum DFA geçiş tablosu", "Birleştirilen durum grupları", "Kelime simülasyonu",
        )
        positions = [output.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("NFA durum sayısı: 6", output)
        self.assertIn("\nDFA durum sayısı: 4", output)
        self.assertIn("Minimum DFA durum sayısı: 3", output)
        self.assertIn("{q0, q2, q4}", output)
        self.assertIn("{D1, D2}", output)
        self.assertIn("DFA tuzak durumu: D3 (∅)", output)
        self.assertIn("Minimum DFA tuzak durumu: M2", output)
        self.assertIn("Ayırt edilebilirlik tablosu", output)
        self.assertEqual(output.count("Girilen düzenli ifade:"), 1)
        self.assertIn("Girilen kelime: ε", output)
        self.assertIn("Başlangıç durumu: M0", output)
        self.assertIn("Okunan semboller: a", output)
        self.assertIn("Ziyaret edilen durumlar: M0 → M2", output)
        self.assertIn("Son durum: M2", output)
        self.assertIn("Geçersiz kelime: Konum 2, 'd' alfabe dışında.", output)
        self.assertEqual(
            [line for line in output.splitlines() if line.startswith("Sonuç:")],
            ["Sonuç: KABUL", "Sonuç: KABUL", "Sonuç: RED", "Sonuç: RED", "Sonuç: RED"],
        )

    def test_pdf_examples_and_changing_regex(self):
        output = self.run_console([
            "(a|b)*abb", "1", "abb", "1", "cabb", "2",
            "a(b|c)+a?", "1", "aca", "1", "a", "2",
            "(ab|c)*b", "1", "abcb", "1", "ab", "0",
        ], from_project_root=True)
        self.assertEqual(
            [line for line in output.splitlines() if line.startswith("Minimum DFA durum sayısı:")],
            ["Minimum DFA durum sayısı: 5", "Minimum DFA durum sayısı: 5", "Minimum DFA durum sayısı: 4"],
        )
        self.assertEqual(
            [line for line in output.splitlines() if line.startswith("Sonuç:")],
            ["Sonuç: KABUL", "Sonuç: RED"] * 3,
        )
        self.assertEqual(output.count("Girilen düzenli ifade:"), 3)

    def test_invalid_inputs_recover_to_valid_regex_and_word(self):
        output = self.run_console([
            "", "a|", "a·b", "A", "(a", "a)", "a?", "9",
            "1", "ε", "1", "", "1", "a ", "1", "a", "0",
        ])
        self.assertEqual(output.count("Geçersiz düzenli ifade:"), 6)
        self.assertIn("Geçersiz seçim. 1, 2 veya 0 girin.", output)
        self.assertIn("Geçersiz kelime: Konum 1, 'ε' alfabe dışında.", output)
        self.assertIn("Geçersiz kelime: Konum 2, ' ' alfabe dışında.", output)
        self.assertEqual(output.count("Girilen düzenli ifade:"), 1)
        self.assertEqual(
            [line for line in output.splitlines() if line.startswith("Sonuç:")],
            ["Sonuç: RED", "Sonuç: KABUL", "Sonuç: RED", "Sonuç: KABUL"],
        )

    def test_exit_and_eof_in_each_menu(self):
        for lines in ([":q"], ["a", "0"], [], ["a"], ["a", "1"], ["(", ":q"]):
            with self.subTest(lines=lines):
                self.run_console(lines)

    def test_same_minimum_dfa_is_passed_to_each_simulation(self):
        with (
            patch("builtins.input", side_effect=["a|b", "1", "a", "1", "c", "0"]),
            patch("main.minimize_dfa_with_table", wraps=main.minimize_dfa_with_table) as minimize,
            patch("main.simulate_word", wraps=main.simulate_word) as simulate,
            redirect_stdout(StringIO()),
        ):
            main.run_console()

        self.assertEqual(minimize.call_count, 1)
        self.assertEqual(simulate.call_count, 2)
        first, second = [call.args[0] for call in simulate.call_args_list]
        self.assertIs(first, second)
        self.assertEqual(first.state_count, 3)

    def test_keyboard_interrupt_exits_cleanly(self):
        buffer = StringIO()
        with patch("builtins.input", side_effect=KeyboardInterrupt), redirect_stdout(buffer):
            main.main([])
        self.assertIn("Program sonlandırıldı.", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
