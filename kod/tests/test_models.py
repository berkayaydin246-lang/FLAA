"""Ortak NFA ve DFA modellerinin elle hazırlanmış veri örnekleriyle testleri."""

import unittest

from models import ALPHABET, DFA, EPSILON, NFA


def complete_dfa_transitions() -> dict[tuple[int, str], int]:
    """İki durumlu, tam bir DFA için bağımsız örnek geçişler."""
    return {
        (0, "a"): 1,
        (0, "b"): 0,
        (0, "c"): 0,
        (1, "a"): 1,
        (1, "b"): 0,
        (1, "c"): 0,
    }


class NFATests(unittest.TestCase):
    def test_multiple_targets_and_epsilon(self):
        nfa = NFA(
            states={0, 1, 2},
            start_state=0,
            accept_states={1, 2},
            transitions={(0, "a"): {1, 2}, (0, EPSILON): {1, 2}},
        )

        self.assertEqual(nfa.alphabet, ("a", "b", "c"))
        self.assertNotIn(EPSILON, nfa.alphabet)
        self.assertEqual(nfa.state_count, 3)
        self.assertEqual(nfa.start_state, 0)
        self.assertEqual(nfa.accept_states, {1, 2})
        self.assertEqual(nfa.targets(0, "a"), {1, 2})
        self.assertEqual(nfa.targets(0, EPSILON), {1, 2})
        self.assertEqual(nfa.targets(1, "b"), set())

    def test_targets_returns_a_copy(self):
        nfa = NFA({0, 1}, 0, {1}, {(0, "a"): {1}})
        targets = nfa.targets(0, "a")
        targets.add(0)
        self.assertEqual(nfa.targets(0, "a"), {1})

    def test_default_transitions_are_independent(self):
        first = NFA({0}, 0, set())
        second = NFA({0}, 0, {0})
        first.transitions[(0, "a")] = {0}
        self.assertEqual(second.transitions, {})

    def test_rejects_invalid_start_or_accept_states(self):
        with self.assertRaises(ValueError):
            NFA({0}, 1, set())
        with self.assertRaises(ValueError):
            NFA({0}, 0, {1})

    def test_rejects_invalid_transitions(self):
        invalid_examples = [
            {(1, "a"): {0}},
            {(0, "a"): {1}},
            {(0, "d"): {0}},
            {(0, "ε"): {0}},
            {(0, "a"): 0},
        ]
        for transitions in invalid_examples:
            with self.subTest(transitions=transitions):
                with self.assertRaises(ValueError):
                    NFA({0}, 0, set(), transitions)

    def test_rejects_wrong_alphabet(self):
        with self.assertRaises(ValueError):
            NFA({0}, 0, set(), alphabet=("a", "b"))


class DFATests(unittest.TestCase):
    def test_complete_transitions_and_state_count(self):
        dfa = DFA({0, 1}, 0, {1}, complete_dfa_transitions())

        self.assertEqual(dfa.alphabet, ALPHABET)
        self.assertEqual(dfa.state_count, 2)
        self.assertEqual(dfa.start_state, 0)
        self.assertEqual(dfa.accept_states, {1})
        self.assertEqual(len(dfa.transitions), dfa.state_count * len(dfa.alphabet))
        self.assertEqual(dfa.target(0, "a"), 1)
        self.assertEqual(dfa.target(1, "b"), 0)

    def test_single_state_complete_dfa(self):
        dfa = DFA({0}, 0, {0}, {(0, "a"): 0, (0, "b"): 0, (0, "c"): 0})
        self.assertEqual(dfa.state_count, 1)
        self.assertEqual(dfa.accept_states, {0})

    def test_rejects_incomplete_transitions(self):
        transitions = complete_dfa_transitions()
        del transitions[(1, "c")]
        with self.assertRaises(ValueError):
            DFA({0, 1}, 0, {1}, transitions)

    def test_rejects_epsilon_and_unknown_symbols(self):
        for invalid_symbol in (EPSILON, "d"):
            with self.subTest(symbol=invalid_symbol):
                transitions = complete_dfa_transitions()
                transitions[(0, invalid_symbol)] = 1
                with self.assertRaises(ValueError):
                    DFA({0, 1}, 0, {1}, transitions)

    def test_rejects_multiple_or_unknown_targets(self):
        for target in ({0, 1}, 2):
            with self.subTest(target=target):
                transitions = complete_dfa_transitions()
                transitions[(0, "a")] = target
                with self.assertRaises(ValueError):
                    DFA({0, 1}, 0, {1}, transitions)

    def test_rejects_invalid_start_or_accept_states(self):
        with self.assertRaises(ValueError):
            DFA({0, 1}, 2, {1}, complete_dfa_transitions())
        with self.assertRaises(ValueError):
            DFA({0, 1}, 0, {2}, complete_dfa_transitions())


if __name__ == "__main__":
    unittest.main()
