"""Alt küme yapısı, tam DFA ve NFA/DFA dil eşdeğerliği testleri."""

from itertools import product
import unittest

from formatter import dfa_table
from models import ALPHABET, DFA, EPSILON, NFA
from regex_parser import parse_regex
from subset_construction import epsilon_closure, move, to_dfa
from thompson import build_nfa
from test_thompson import accepts_nfa


def example_nfa() -> NFA:
    """Çok hedefli geçiş, epsilon döngüsü ve erişilemeyen kabul durumu."""
    return NFA({0, 1, 2, 3, 4, 9}, 0, {4, 9}, {
        (0, EPSILON): {1, 2},
        (1, EPSILON): {2},
        (2, EPSILON): {0, 2},
        (1, "a"): {3},
        (2, "a"): {4},
        (3, EPSILON): {4},
        (4, "b"): {4},
        (9, "c"): {9},
    })


def reference_closure(nfa: NFA, states: set[int] | frozenset[int]) -> frozenset[int]:
    """Testte epsilon kenarlarını sabit noktaya kadar tarayan bağımsız hesap."""
    reached = set(states)
    while True:
        previous_size = len(reached)
        for (source, symbol), targets in nfa.transitions.items():
            if source in reached and symbol is EPSILON:
                reached.update(targets)
        if len(reached) == previous_size:
            return frozenset(reached)


def accepts_dfa(dfa: DFA, word: str) -> bool:
    """Test için tek hedefli geçiş tablosunu kelime boyunca takip eder."""
    state = dfa.start_state
    for symbol in word:
        if symbol not in dfa.alphabet:
            return False
        state = dfa.target(state, symbol)
    return state in dfa.accept_states


class SubsetConstructionTests(unittest.TestCase):
    def assert_conversion(self, nfa: NFA, dfa: DFA, subsets: dict[int, frozenset[int]]):
        self.assertEqual(dfa.alphabet, ("a", "b", "c"))
        self.assertEqual(dfa.start_state, 0)
        self.assertEqual(dfa.states, set(range(dfa.state_count)))
        self.assertEqual(set(subsets), dfa.states)
        self.assertEqual(len(set(subsets.values())), dfa.state_count)
        self.assertEqual(subsets[dfa.start_state], reference_closure(nfa, {nfa.start_state}))
        self.assertEqual(dfa.accept_states, {
            state for state, subset in subsets.items()
            if subset.intersection(nfa.accept_states)
        })

        # Tam deterministik tablo tam olarak Q x {a,b,c} anahtarlarına sahiptir.
        self.assertEqual(set(dfa.transitions), {
            (state, symbol) for state in dfa.states for symbol in ALPHABET
        })
        self.assertEqual(len(dfa.transitions), dfa.state_count * 3)

        # Her hedef kümeyi, üretim algoritmasının kapanış/move yardımcılarını kullanmadan doğrula.
        for state, subset in subsets.items():
            self.assertIsInstance(subset, frozenset)
            self.assertTrue(subset.issubset(nfa.states))
            self.assertEqual(subset, reference_closure(nfa, subset))
            for symbol in ALPHABET:
                reached = set()
                for source in subset:
                    reached.update(nfa.transitions.get((source, symbol), set()))
                target = dfa.target(state, symbol)
                self.assertIs(type(target), int)
                self.assertIn(target, dfa.states)
                self.assertEqual(subsets[target], reference_closure(nfa, reached))

        reachable = {dfa.start_state}
        pending = [dfa.start_state]
        while pending:
            state = pending.pop()
            for symbol in ALPHABET:
                target = dfa.target(state, symbol)
                if target not in reachable:
                    reachable.add(target)
                    pending.append(target)
        self.assertEqual(reachable, dfa.states)

        for state, subset in subsets.items():
            if not subset:
                self.assertNotIn(state, dfa.accept_states)
                for symbol in ALPHABET:
                    self.assertEqual(dfa.target(state, symbol), state)

    def test_epsilon_closure_with_cycles_and_empty_set(self):
        nfa = example_nfa()
        initial = {0}
        self.assertEqual(epsilon_closure(nfa, initial), frozenset({0, 1, 2}))
        self.assertEqual(initial, {0})
        self.assertEqual(epsilon_closure(nfa, frozenset({1, 3})), frozenset({0, 1, 2, 3, 4}))
        self.assertEqual(epsilon_closure(nfa, {4}), frozenset({4}))
        self.assertEqual(epsilon_closure(nfa, set()), frozenset())

    def test_move_collects_targets_without_epsilon_steps(self):
        nfa = example_nfa()
        self.assertEqual(move(nfa, {0}, "a"), set())
        self.assertEqual(move(nfa, {1, 2}, "a"), {3, 4})
        self.assertEqual(move(nfa, {3}, "b"), set())
        self.assertEqual(move(nfa, {3, 4}, "b"), {4})
        self.assertEqual(move(nfa, frozenset(), "c"), set())

    def test_invalid_helper_inputs(self):
        nfa = example_nfa()
        with self.assertRaises(ValueError):
            epsilon_closure(nfa, {99})
        with self.assertRaises(ValueError):
            move(nfa, {99}, "a")
        for symbol in (EPSILON, "d", "ε"):
            with self.subTest(symbol=symbol):
                with self.assertRaises(ValueError):
                    move(nfa, {0}, symbol)

    def test_exact_single_literal_dfa(self):
        nfa = build_nfa(parse_regex("a"))
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        self.assertEqual(subsets, {
            0: frozenset({0}), 1: frozenset({1}), 2: frozenset(),
        })
        self.assertEqual(dfa.accept_states, {1})
        self.assertEqual(dfa.transitions, {
            (0, "a"): 1, (0, "b"): 2, (0, "c"): 2,
            (1, "a"): 2, (1, "b"): 2, (1, "c"): 2,
            (2, "a"): 2, (2, "b"): 2, (2, "c"): 2,
        })

    def test_exact_union_dfa_and_mapping(self):
        nfa = build_nfa(parse_regex("a|b"))
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        self.assertEqual(subsets, {
            0: frozenset({0, 2, 4}),
            1: frozenset({1, 5}),
            2: frozenset({3, 5}),
            3: frozenset(),
        })
        self.assertEqual(dfa.accept_states, {1, 2})
        self.assertEqual(dfa.transitions, {
            (0, "a"): 1, (0, "b"): 2, (0, "c"): 3,
            (1, "a"): 3, (1, "b"): 3, (1, "c"): 3,
            (2, "a"): 3, (2, "b"): 3, (2, "c"): 3,
            (3, "a"): 3, (3, "b"): 3, (3, "c"): 3,
        })

    def test_closure_after_move_finds_accepting_state(self):
        nfa = NFA({0, 1, 2}, 0, {2}, {(0, "a"): {1}, (1, EPSILON): {2}})
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        self.assertEqual(subsets[dfa.target(0, "a")], frozenset({1, 2}))
        self.assertTrue(accepts_dfa(dfa, "a"))
        self.assertFalse(accepts_dfa(dfa, ""))

    def test_only_reachable_states_and_multiple_nfa_accept_states(self):
        nfa = example_nfa()
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        self.assertEqual(subsets, {
            0: frozenset({0, 1, 2}),
            1: frozenset({3, 4}),
            2: frozenset(),
            3: frozenset({4}),
        })
        self.assertEqual(dfa.accept_states, {1, 3})
        self.assertTrue(all(9 not in subset for subset in subsets.values()))

    def test_missing_c_transitions_all_reach_trap(self):
        for expression in ("a", "ab", "a|b", "(a|b)*abb"):
            with self.subTest(expression=expression):
                nfa = build_nfa(parse_regex(expression))
                dfa, subsets = to_dfa(nfa)
                self.assert_conversion(nfa, dfa, subsets)
                trap = next(state for state, subset in subsets.items() if not subset)
                for state in dfa.states:
                    self.assertEqual(dfa.target(state, "c"), trap)
                for symbol in ALPHABET:
                    self.assertEqual(dfa.target(trap, symbol), trap)

    def test_only_c_literal_still_has_a_and_b(self):
        nfa = build_nfa(parse_regex("c"))
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        trap = dfa.target(0, "a")
        self.assertEqual(subsets[trap], frozenset())
        self.assertEqual(dfa.target(0, "b"), trap)
        self.assertTrue(accepts_dfa(dfa, "c"))

    def test_no_unreachable_trap_for_full_alphabet_star(self):
        nfa = build_nfa(parse_regex("(a|b|c)*"))
        dfa, subsets = to_dfa(nfa)
        self.assert_conversion(nfa, dfa, subsets)
        self.assertNotIn(frozenset(), subsets.values())
        self.assertEqual(dfa.accept_states, dfa.states)

    def test_start_acceptance_and_epsilon_cycles(self):
        for expression, accepts_empty in (
            ("a*", True), ("a?", True), ("(a?)*", True), ("(a*)+", True), ("a+", False),
        ):
            with self.subTest(expression=expression):
                nfa = build_nfa(parse_regex(expression))
                dfa, subsets = to_dfa(nfa)
                self.assert_conversion(nfa, dfa, subsets)
                self.assertEqual(accepts_dfa(dfa, ""), accepts_empty)

    def test_empty_language_and_epsilon_only_nfa(self):
        for accepts_empty in (True, False):
            with self.subTest(accepts_empty=accepts_empty):
                accept_states = {7} if accepts_empty else set()
                nfa = NFA({7}, 7, accept_states)
                dfa, subsets = to_dfa(nfa)
                self.assert_conversion(nfa, dfa, subsets)
                self.assertEqual(subsets, {0: frozenset({7}), 1: frozenset()})
                self.assertEqual(accepts_dfa(dfa, ""), accepts_empty)
                self.assertFalse(accepts_dfa(dfa, "c"))

    def test_nfa_and_dfa_acceptance_for_all_short_words(self):
        expressions = (
            "a", "b", "c", "ab", "a|b", "a*", "a+", "a?",
            "(a|b)*abb", "a(b|c)+a?", "(ab|c)*b", "((a|b)c)*",
            "(a?)*", "(a*)+", "(a|b|c)*",
        )
        for expression in expressions:
            nfa = build_nfa(parse_regex(expression))
            dfa, subsets = to_dfa(nfa)
            self.assert_conversion(nfa, dfa, subsets)
            for length in range(5):
                for symbols in product(ALPHABET, repeat=length):
                    word = "".join(symbols)
                    with self.subTest(expression=expression, word=word):
                        self.assertEqual(accepts_dfa(dfa, word), accepts_nfa(nfa, word))

    def test_longer_words_and_invalid_symbols(self):
        cases = (
            ("(a|b)*abb", ("abababb", "bbbaabbc", "aabbd")),
            ("a(b|c)+a?", ("abccbcba", "abccc", "abccac")),
            ("(ab|c)*b", ("abccabcb", "abccab", "abcε")),
        )
        for expression, words in cases:
            nfa = build_nfa(parse_regex(expression))
            dfa, _ = to_dfa(nfa)
            for word in words:
                with self.subTest(expression=expression, word=word):
                    self.assertEqual(accepts_dfa(dfa, word), accepts_nfa(nfa, word))

    def test_repeated_conversion_has_stable_ids_and_preserves_nfa(self):
        nfa = build_nfa(parse_regex("(a|b)*abb"))
        original_transitions = {key: targets.copy() for key, targets in nfa.transitions.items()}
        first_dfa, first_subsets = to_dfa(nfa)
        to_dfa(build_nfa(parse_regex("c")))
        second_dfa, second_subsets = to_dfa(nfa)
        self.assertEqual(first_dfa, second_dfa)
        self.assertEqual(first_subsets, second_subsets)
        self.assertEqual(nfa.transitions, original_transitions)
        self.assertIsNot(first_dfa.transitions, second_dfa.transitions)

    def test_dfa_table_shows_nfa_subsets_and_c_column(self):
        nfa = build_nfa(parse_regex("a|b"))
        dfa, subsets = to_dfa(nfa)
        self.assertEqual(dfa_table(dfa, nfa_subsets=subsets), [
            ["Durum", "NFA durum kümesi", "a", "b", "c"],
            ["→D0", "{q0, q2, q4}", "D1", "D2", "D3"],
            ["*D1", "{q1, q5}", "D3", "D3", "D3"],
            ["*D2", "{q3, q5}", "D3", "D3", "D3"],
            ["D3", "∅", "D3", "D3", "D3"],
        ])


if __name__ == "__main__":
    unittest.main()
