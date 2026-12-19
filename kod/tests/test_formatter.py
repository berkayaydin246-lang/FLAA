"""Tablo biçimlendirmesinin geçiş ekleme sırasından bağımsız olduğunu doğrular."""

import unittest

from formatter import dfa_table, format_table, nfa_table
from models import DFA, EPSILON, NFA


class FormatterTests(unittest.TestCase):
    def test_nfa_state_and_target_order(self):
        nfa = NFA(
            {10, 2, 0},
            0,
            {10},
            {(0, EPSILON): {10, 2}, (0, "a"): {10, 2}},
        )

        self.assertEqual(
            nfa_table(nfa),
            [
                ["Durum", "a", "b", "c", "ε"],
                ["→q0", "{q2, q10}", "∅", "∅", "{q2, q10}"],
                ["q2", "∅", "∅", "∅", "∅"],
                ["*q10", "∅", "∅", "∅", "∅"],
            ],
        )

    def test_same_nfa_in_different_insertion_order(self):
        first = NFA({0, 1, 2}, 0, {2}, {(0, "a"): {1, 2}, (1, EPSILON): {2}})
        second = NFA({2, 0, 1}, 0, {2}, {(1, EPSILON): {2}, (0, "a"): {2, 1}})

        self.assertEqual(format_table(nfa_table(first)), format_table(nfa_table(second)))

    def test_dfa_and_minimum_dfa_labels(self):
        transitions = {
            (1, "c"): 1, (1, "b"): 1, (1, "a"): 1,
            (0, "c"): 1, (0, "b"): 1, (0, "a"): 0,
        }
        dfa = DFA({1, 0}, 0, {0}, transitions)

        self.assertEqual(
            dfa_table(dfa),
            [["Durum", "a", "b", "c"], ["→*D0", "D0", "D1", "D1"], ["D1", "D1", "D1", "D1"]],
        )
        self.assertEqual(
            dfa_table(dfa, prefix="M"),
            [["Durum", "a", "b", "c"], ["→*M0", "M0", "M1", "M1"], ["M1", "M1", "M1", "M1"]],
        )

    def test_format_table_aligns_columns(self):
        rows = [["Durum", "a"], ["→q0", "{q1, q2}"], ["*q2", "∅"]]
        self.assertEqual(
            format_table(rows),
            "Durum | a\n------+---------\n→q0   | {q1, q2}\n*q2   | ∅",
        )


if __name__ == "__main__":
    unittest.main()
