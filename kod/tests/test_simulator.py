"""Minimum DFA simülasyonu, iz bilgisi, boş kelime ve hatalı girdi testleri."""

from itertools import product
import unittest

from formatter import simulation_steps_table
from minimizer import minimize_dfa
from models import ALPHABET, DFA
from regex_parser import parse_regex
from simulator import simulate_word
from subset_construction import to_dfa
from thompson import build_nfa
from test_thompson import accepts_nfa


def minimum_for_regex(expression: str) -> DFA:
    nfa = build_nfa(parse_regex(expression))
    dfa, _ = to_dfa(nfa)
    minimum, _ = minimize_dfa(dfa)
    return minimum


class SimulatorTests(unittest.TestCase):
    def test_acceptance_and_complete_result_information(self):
        minimum = minimum_for_regex("ab")
        result = simulate_word(minimum, "ab")

        self.assertEqual(result.word, "ab")
        self.assertEqual(result.start_state, minimum.start_state)
        self.assertEqual(result.read_symbols, "ab")
        self.assertEqual(result.state_trace, [0, 1, 3])
        self.assertEqual(result.final_state, 3)
        self.assertTrue(result.accepted)
        self.assertIsNone(result.invalid_index)

    def test_all_symbols_traversed_after_trap(self):
        minimum = minimum_for_regex("a")
        result = simulate_word(minimum, "abcc")
        self.assertEqual(result.state_trace, [0, 1, 2, 2, 2])
        self.assertEqual(result.read_symbols, "abcc")
        self.assertEqual(result.final_state, 2)
        self.assertFalse(result.accepted)

    def test_empty_word_accepts_exactly_when_start_is_accepting(self):
        for expression, expected in (("a*", True), ("a?", True), ("a+", False), ("a", False)):
            with self.subTest(expression=expression):
                minimum = minimum_for_regex(expression)
                result = simulate_word(minimum, "")
                self.assertEqual(result.word, "")
                self.assertEqual(result.read_symbols, "")
                self.assertEqual(result.state_trace, [minimum.start_state])
                self.assertEqual(result.start_state, result.final_state)
                self.assertEqual(result.accepted, expected)
                self.assertIsNone(result.invalid_index)

    def test_invalid_character_rejects_even_after_accepting_state(self):
        minimum = minimum_for_regex("a")
        result = simulate_word(minimum, "adbbb")
        self.assertEqual(result.word, "adbbb")
        self.assertEqual(result.state_trace, [0, 1])
        self.assertEqual(result.read_symbols, "a")
        self.assertEqual(result.invalid_index, 1)
        self.assertIn(result.final_state, minimum.accept_states)
        self.assertFalse(result.accepted)

    def test_invalid_first_character_and_whitespace(self):
        minimum = minimum_for_regex("a*")
        for word, position in (("d", 0), ("A", 0), ("ε", 0), (" a", 0), ("a ", 1), ("a\t", 1)):
            with self.subTest(word=word):
                result = simulate_word(minimum, word)
                self.assertEqual(result.invalid_index, position)
                self.assertEqual(result.read_symbols, word[:position])
                self.assertEqual(len(result.state_trace), position + 1)
                self.assertFalse(result.accepted)

    def test_minimum_dfa_states_and_repeated_calls(self):
        minimum = minimum_for_regex("a|b")
        first = simulate_word(minimum, "a")
        second = simulate_word(minimum, "b")
        rejected = simulate_word(minimum, "c")
        self.assertEqual(minimum.state_count, 3)
        self.assertEqual(first.state_trace, [0, 1])
        self.assertEqual(first.state_trace, second.state_trace)
        self.assertEqual(rejected.state_trace, [0, 2])
        self.assertTrue(first.accepted)
        self.assertTrue(second.accepted)
        self.assertFalse(rejected.accepted)
        self.assertIsNot(first.state_trace, second.state_trace)

    def test_nonzero_start_state(self):
        minimum = DFA({7}, 7, {7}, {
            (7, "a"): 7, (7, "b"): 7, (7, "c"): 7,
        })
        result = simulate_word(minimum, "abc")
        self.assertEqual(result.state_trace, [7, 7, 7, 7])
        self.assertTrue(result.accepted)

    def test_simulation_step_table_includes_initial_state_and_consumed_symbols(self):
        minimum = minimum_for_regex("a")
        result = simulate_word(minimum, "ab")
        self.assertEqual(simulation_steps_table(result), [
            ["Adım", "Sembol", "Önceki durum", "Sonraki durum"],
            ["0", "—", "—", "M0"],
            ["1", "a", "M0", "M1"],
            ["2", "b", "M1", "M2"],
        ])
        invalid = simulate_word(minimum, "ad")
        self.assertEqual(simulation_steps_table(invalid), simulation_steps_table(result)[:3])

    def test_end_to_end_acceptance_and_trace_for_all_short_words(self):
        expressions = (
            "a|b", "a*", "a+", "a?", "(a|b)*abb", "a(b|c)+a?",
            "(ab|c)*b", "((a|b)c)*", "(a?)*", "(a|b|c)*",
        )
        for expression in expressions:
            nfa = build_nfa(parse_regex(expression))
            dfa, _ = to_dfa(nfa)
            minimum, _ = minimize_dfa(dfa)
            for length in range(5):
                for symbols in product(ALPHABET, repeat=length):
                    word = "".join(symbols)
                    with self.subTest(expression=expression, word=word):
                        result = simulate_word(minimum, word)
                        self.assertEqual(result.accepted, accepts_nfa(nfa, word))
                        self.assertEqual(result.read_symbols, word)
                        self.assertIsNone(result.invalid_index)
                        self.assertEqual(len(result.state_trace), length + 1)
                        self.assertEqual(result.start_state, minimum.start_state)
                        for index, symbol in enumerate(word):
                            self.assertEqual(
                                minimum.target(result.state_trace[index], symbol),
                                result.state_trace[index + 1],
                            )


if __name__ == "__main__":
    unittest.main()
