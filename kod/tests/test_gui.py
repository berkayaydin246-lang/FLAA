"""Gerçek Tk widget'larıyla dönüşüm, temizleme, simülasyon ve görünüm testleri."""

import tkinter as tk
import unittest
from unittest.mock import patch

from formatter import dfa_table, minimization_groups_table, nfa_table
from gui import AutomataStudio, EXAMPLES
from minimizer import minimize_dfa_with_table
from regex_parser import parse_regex
from subset_construction import to_dfa
from thompson import build_nfa


def table_values(table):
    return [list(table.tree.item(item, "values")) for item in table.tree.get_children()]


class GuiTests(unittest.TestCase):
    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()
        self.errors = []
        self.root.report_callback_exception = lambda *error: self.errors.append(error)
        self.app = AutomataStudio(self.root)
        self.root.update()

    def tearDown(self):
        self.root.update_idletasks()
        self.root.destroy()
        self.assertEqual(self.errors, [])

    def convert(self, expression):
        self.app.expression.set(expression)
        self.app.convert_button.invoke()
        self.root.update()

    def test_pdf_examples_match_algorithm_outputs(self):
        for expression, count in zip(EXAMPLES[:3], (5, 5, 4)):
            with self.subTest(expression=expression):
                self.convert(expression)
                nfa = build_nfa(parse_regex(expression))
                dfa, subsets = to_dfa(nfa)
                result = minimize_dfa_with_table(dfa)
                self.assertEqual(self.app.minimum.state_count, count)
                self.assertEqual(table_values(self.app.nfa_table), nfa_table(nfa)[1:])
                self.assertEqual(table_values(self.app.dfa_table), dfa_table(dfa, nfa_subsets=subsets)[1:])
                self.assertEqual(table_values(self.app.minimum_table), dfa_table(result.minimum_dfa, prefix="M")[1:])
                self.assertEqual(table_values(self.app.groups_table), minimization_groups_table(result)[1:])
                self.assertIn("Tam DFA Evet", self.app.minimum_info.get())

    def test_expression_edit_invalidates_old_results_immediately(self):
        self.convert("a*")
        self.app.empty_button.invoke()
        self.assertTrue(self.app.simulation_result.accepted)
        self.app.expression.set("a|")
        self.assertIsNone(self.app.minimum)
        self.assertIsNone(self.app.simulation_result)
        for table in self.app.tables:
            self.assertEqual(table.tree.get_children(), ())
        self.assertTrue(self.app.simulate_button.instate(["disabled"]))
        self.app.convert_button.invoke()
        self.assertIn("Konum 2", self.app.status.get())
        self.assertIsNone(self.app.minimum)
        self.convert("ab")
        self.assertIsNotNone(self.app.minimum)

    def test_invalid_regex_and_recovery(self):
        for expression in ("", "a(", "d", "a·b", "()", "a b"):
            with self.subTest(expression=expression):
                self.convert(expression)
                self.assertIsNone(self.app.minimum)
                self.assertIn("tamamlanamadı", self.app.status.get())
        self.convert("c")
        self.assertEqual(self.app.minimum.state_count, 3)

    def test_same_minimum_acceptance_rejection_and_navigation(self):
        self.convert("(a|b)*abb")
        minimum = self.app.minimum
        self.app.word.set("abb")
        self.app.simulate_button.invoke()
        self.assertTrue(self.app.simulation_result.accepted)
        self.assertIn("KABUL", self.app.feedback.get())
        self.assertEqual(len(table_values(self.app.steps_table)), 4)
        self.app.next_button.invoke()
        self.assertEqual(self.app.current_step, 1)
        self.app.next_button.invoke()
        self.app.back_button.invoke()
        self.assertEqual(self.app.current_step, 1)
        self.app.restart_button.invoke()
        self.assertEqual(self.app.current_step, 0)
        for _ in range(5):
            self.app.next_button.invoke()
        self.assertEqual(self.app.current_step, 3)
        self.assertTrue(self.app.next_button.instate(["disabled"]))
        self.app.word.set("c")
        self.assertIsNone(self.app.simulation_result)
        self.app.simulate_button.invoke()
        self.assertFalse(self.app.simulation_result.accepted)
        self.assertIs(self.app.minimum, minimum)

    def test_empty_and_invalid_words(self):
        self.convert("a*")
        self.app.empty_button.invoke()
        self.assertTrue(self.app.simulation_result.accepted)
        self.assertEqual(len(table_values(self.app.steps_table)), 1)
        self.assertTrue(self.app.next_button.instate(["disabled"]))
        for word, position in (("ad", 2), (" a", 1), ("ε", 1), ("a ", 2)):
            with self.subTest(word=word):
                self.app.word.set(word)
                self.app.simulate_button.invoke()
                self.assertIn(f"konum {position}", self.app.feedback.get())
                self.assertIn("RED", self.app.feedback.get())
        self.convert("a+")
        self.app.empty_button.invoke()
        self.assertFalse(self.app.simulation_result.accepted)

    def test_examples_and_clear_button(self):
        self.app.examples.set(EXAMPLES[1])
        self.app.examples.event_generate("<<ComboboxSelected>>")
        self.root.update()
        self.assertEqual(self.app.expression.get(), EXAMPLES[1])
        self.assertEqual(self.app.minimum.state_count, 5)
        self.app.clear_button.invoke()
        self.assertEqual(self.app.expression.get(), "")
        self.assertEqual(self.app.word.get(), "")
        self.assertIsNone(self.app.minimum)
        self.assertTrue(self.app.empty_button.instate(["disabled"]))

    def test_resize_and_scrollbars_keep_tables_accessible(self):
        self.convert("a" * 24)
        self.root.deiconify()
        self.root.geometry("1000x800")
        self.root.update()
        for index in range(4):
            self.app.notebook.select(index)
            self.root.update()
            for table in self.app.tables:
                if table.winfo_ismapped():
                    self.assertGreater(table.tree.winfo_width(), 100)
                    self.assertGreater(table.tree.winfo_height(), 65)
        self.app.notebook.select(2)
        self.root.update()
        marks = self.app.marks_table.tree
        self.assertLess(marks.xview()[1], 1.0)
        marks.xview_moveto(1)
        self.assertAlmostEqual(marks.xview()[1], 1.0, places=2)
        self.app.notebook.select(0)
        self.root.update()
        tree = self.app.nfa_table.tree
        tree.see(tree.get_children()[-1])
        self.root.update()
        self.assertAlmostEqual(tree.yview()[1], 1.0, places=2)

    def test_gui_entry_point_dispatch(self):
        from main import main

        with patch("gui.run_gui") as launch:
            main(["--gui"])
        launch.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
