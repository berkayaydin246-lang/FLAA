"""Tablo doldurma, dil eşdeğerliği ve minimumluk testleri."""

from collections import deque
from itertools import combinations
from random import Random
import unittest

from formatter import dfa_table, distinguishability_table, minimization_groups_table
from minimizer import minimize_dfa, minimize_dfa_with_table
from models import ALPHABET, DFA, MinimizationResult
from regex_parser import parse_regex
from subset_construction import to_dfa
from thompson import build_nfa


def distinguishing_word(
    left: DFA, right: DFA, left_start: int, right_start: int
) -> str | None:
    """Ürün durumlarında arama yaparak ayırt eden en kısa kelimeyi bulur.

    None sonucu eşdeğerlik, boş metin sonucu ise epsilon ile ayırt edilme demektir.
    """
    pending = deque([(left_start, right_start, "")])
    visited = {(left_start, right_start)}

    while pending:
        p, q, word = pending.popleft()
        if (p in left.accept_states) != (q in right.accept_states):
            return word

        for symbol in ALPHABET:
            next_p = left.target(p, symbol)
            next_q = right.target(q, symbol)
            target = (next_p, next_q)
            if target not in visited:
                visited.add(target)
                pending.append((next_p, next_q, word + symbol))

    return None


def reachable_states(dfa: DFA) -> set[int]:
    """Testte başlangıçtan bütün erişilebilir durumları denetler."""
    reached = set()
    pending = [dfa.start_state]
    while pending:
        state = pending.pop()
        if state in reached:
            continue
        reached.add(state)
        for symbol in ALPHABET:
            pending.append(dfa.target(state, symbol))
    return reached


def dfa_for_regex(expression: str) -> DFA:
    dfa, _ = to_dfa(build_nfa(parse_regex(expression)))
    return dfa


class MinimizerTests(unittest.TestCase):
    def assert_minimization(self, original: DFA, result: MinimizationResult):
        minimum = result.minimum_dfa
        reached = reachable_states(original)
        self.assertEqual(minimum.alphabet, ("a", "b", "c"))
        self.assertEqual(minimum.states, set(range(minimum.state_count)))
        self.assertEqual(minimum.start_state, 0)
        self.assertEqual(reachable_states(minimum), minimum.states)
        self.assertEqual(set(result.groups), minimum.states)
        self.assertEqual(result.unreachable_states, frozenset(original.states - reached))

        # Eşdeğerlik sınıfları erişilebilir durumları eksiksiz ve çakışmadan kapsar.
        old_to_new = {}
        for new_state, group in result.groups.items():
            self.assertTrue(group)
            for old_state in group:
                self.assertNotIn(old_state, old_to_new)
                old_to_new[old_state] = new_state
                self.assertEqual(old_state in original.accept_states, new_state in minimum.accept_states)
        self.assertEqual(set(old_to_new), reached)
        self.assertEqual(old_to_new[original.start_state], minimum.start_state)

        self.assertEqual(set(minimum.transitions), {
            (state, symbol) for state in minimum.states for symbol in ALPHABET
        })
        self.assertEqual(len(minimum.transitions), 3 * minimum.state_count)
        for old_state, new_state in old_to_new.items():
            for symbol in ALPHABET:
                self.assertEqual(
                    old_to_new[original.target(old_state, symbol)],
                    minimum.target(new_state, symbol),
                )

        # Tüm çiftlerin işaretlerini, bağımsız ve kesin ürün durumları aramasıyla denetle.
        self.assertEqual(set(result.pair_marks), set(combinations(sorted(reached), 2)))
        for (left, right), marked in result.pair_marks.items():
            witness = distinguishing_word(original, original, left, right)
            self.assertEqual(marked, witness is not None, (left, right, witness))
            self.assertEqual(old_to_new[left] == old_to_new[right], not marked)

        # Başlangıç durumlarından hiçbir ayırt edici kelime bulunamıyorsa diller aynıdır.
        self.assertIsNone(distinguishing_word(
            original, minimum, original.start_state, minimum.start_state
        ))

        # Minimum DFA'da farklı her durum çifti bir kelimeyle ayırt edilebilmelidir.
        for left, right in combinations(sorted(minimum.states), 2):
            self.assertIsNotNone(distinguishing_word(minimum, minimum, left, right))

    def test_exact_union_minimization_and_pair_marks(self):
        original = dfa_for_regex("a|b")
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.groups, {
            0: frozenset({0}), 1: frozenset({1, 2}), 2: frozenset({3}),
        })
        self.assertEqual(result.pair_marks, {
            (0, 1): True, (0, 2): True, (0, 3): True,
            (1, 2): False, (1, 3): True, (2, 3): True,
        })
        self.assertEqual(result.minimum_dfa.accept_states, {1})
        self.assertEqual(result.minimum_dfa.transitions, {
            (0, "a"): 1, (0, "b"): 1, (0, "c"): 2,
            (1, "a"): 2, (1, "b"): 2, (1, "c"): 2,
            (2, "a"): 2, (2, "b"): 2, (2, "c"): 2,
        })

    def test_unreachable_states_are_removed_before_filling(self):
        original = DFA({4, 7, 9, 20, 21}, 4, {7, 20}, {
            (4, "a"): 7, (4, "b"): 9, (4, "c"): 9,
            (7, "a"): 9, (7, "b"): 9, (7, "c"): 9,
            (9, "a"): 9, (9, "b"): 9, (9, "c"): 9,
            (20, "a"): 20, (20, "b"): 20, (20, "c"): 20,
            (21, "a"): 21, (21, "b"): 21, (21, "c"): 21,
        })
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.unreachable_states, frozenset({20, 21}))
        self.assertEqual(result.groups, {
            0: frozenset({4}), 1: frozenset({7}), 2: frozenset({9}),
        })

    def test_marking_requires_multiple_passes(self):
        original = dfa_for_regex("aaa")
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.minimum_dfa.state_count, 5)
        self.assertTrue(all(result.pair_marks.values()))
        trap = original.target(original.start_state, "b")
        self.assertEqual(distinguishing_word(original, original, original.start_state, trap), "aaa")

    def test_equivalent_dead_states_merge_into_one_trap(self):
        original = DFA({0, 1, 2, 3}, 0, {1}, {
            (0, "a"): 1, (0, "b"): 2, (0, "c"): 3,
            (1, "a"): 2, (1, "b"): 2, (1, "c"): 2,
            (2, "a"): 2, (2, "b"): 3, (2, "c"): 2,
            (3, "a"): 3, (3, "b"): 2, (3, "c"): 3,
        })
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.minimum_dfa.state_count, 3)
        self.assertEqual(result.groups[2], frozenset({2, 3}))
        self.assertNotIn(2, result.minimum_dfa.accept_states)
        for symbol in ALPHABET:
            self.assertEqual(result.minimum_dfa.target(2, symbol), 2)

    def test_c_symbol_can_distinguish_states(self):
        original = DFA({0, 1, 2, 3}, 0, {3}, {
            (0, "a"): 1, (0, "b"): 2, (0, "c"): 2,
            (1, "a"): 1, (1, "b"): 1, (1, "c"): 3,
            (2, "a"): 2, (2, "b"): 2, (2, "c"): 2,
            (3, "a"): 3, (3, "b"): 3, (3, "c"): 3,
        })
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.minimum_dfa.state_count, 4)
        self.assertTrue(result.pair_marks[(1, 2)])
        self.assertEqual(distinguishing_word(original, original, 1, 2), "c")

    def test_start_state_merges_with_equivalent_accept_state(self):
        original = dfa_for_regex("a*")
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.groups[0], frozenset({0, 1}))
        self.assertIn(result.minimum_dfa.start_state, result.minimum_dfa.accept_states)
        self.assertEqual(result.minimum_dfa.state_count, 2)

    def test_universal_language_needs_no_trap(self):
        original = dfa_for_regex("(a|b|c)*")
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.minimum_dfa.state_count, 1)
        self.assertEqual(result.minimum_dfa.accept_states, {0})
        self.assertEqual(result.groups[0], frozenset(original.states))
        for symbol in ALPHABET:
            self.assertEqual(result.minimum_dfa.target(0, symbol), 0)

    def test_empty_language_merges_all_reachable_states(self):
        original = DFA({7, 9}, 7, set(), {
            (7, "a"): 9, (7, "b"): 7, (7, "c"): 9,
            (9, "a"): 9, (9, "b"): 9, (9, "c"): 7,
        })
        result = minimize_dfa_with_table(original)
        self.assert_minimization(original, result)
        self.assertEqual(result.minimum_dfa.state_count, 1)
        self.assertEqual(result.minimum_dfa.accept_states, set())
        self.assertEqual(result.groups, {0: frozenset({7, 9})})

    def test_single_state_and_empty_distinguishability_table(self):
        for accepting in (True, False):
            with self.subTest(accepting=accepting):
                original = DFA({7}, 7, {7} if accepting else set(), {
                    (7, "a"): 7, (7, "b"): 7, (7, "c"): 7,
                })
                result = minimize_dfa_with_table(original)
                self.assert_minimization(original, result)
                self.assertEqual(result.minimum_dfa.state_count, 1)
                self.assertEqual(result.pair_marks, {})
                self.assertEqual(distinguishability_table(result), [["Durum", "D7"], ["D7", "—"]])

    def test_expected_minimum_counts_and_exact_language_equivalence(self):
        examples = (
            ("a", 3), ("ab", 4), ("a|b", 3), ("a*", 2), ("a+", 3), ("a?", 3),
            ("a|bc", 4), ("ab*", 3), ("(a|b)c", 4), ("(ab)*", 3),
            ("(a|b|c)*", 1), ("(a|b)*abb", 5), ("a(b|c)+a?", 5),
            ("(ab|c)*b", 4), ("((a|b)c)*", 3), ("(a?)*", 2), ("a+?", 2),
        )
        for expression, count in examples:
            with self.subTest(expression=expression):
                original = dfa_for_regex(expression)
                result = minimize_dfa_with_table(original)
                self.assert_minimization(original, result)
                self.assertEqual(result.minimum_dfa.state_count, count)

    def test_varied_complete_dfas_with_fixed_seed(self):
        random = Random(305)
        for count in range(1, 9):
            ordered_states = list(range(3, 3 + count * 2, 2))
            for example in range(10):
                with self.subTest(count=count, example=example):
                    original = DFA(
                        states=set(ordered_states),
                        start_state=random.choice(ordered_states),
                        accept_states={
                            state for state in ordered_states if random.choice((True, False))
                        },
                        transitions={
                            (state, symbol): random.choice(ordered_states)
                            for state in ordered_states
                            for symbol in ALPHABET
                        },
                    )
                    self.assert_minimization(original, minimize_dfa_with_table(original))

    def test_required_trap_counts_and_c_transitions(self):
        for expression, count in (("a", 3), ("a|b", 3), ("(a|b)*abb", 5)):
            with self.subTest(expression=expression):
                result = minimize_dfa_with_table(dfa_for_regex(expression))
                minimum = result.minimum_dfa
                self.assertEqual(minimum.state_count, count)
                trap = minimum.target(minimum.start_state, "c")
                self.assertNotIn(trap, minimum.accept_states)
                for state in minimum.states:
                    self.assertEqual(minimum.target(state, "c"), trap)
                for symbol in ALPHABET:
                    self.assertEqual(minimum.target(trap, symbol), trap)

    def test_minimization_idempotence_and_preservation_of_original(self):
        original = dfa_for_regex("(a|b)*abb")
        original_transitions = original.transitions.copy()
        first = minimize_dfa_with_table(original)
        second = minimize_dfa_with_table(original)
        again = minimize_dfa_with_table(first.minimum_dfa)
        self.assert_minimization(first.minimum_dfa, again)
        self.assertEqual(first, second)
        self.assertEqual(first.minimum_dfa, again.minimum_dfa)
        self.assertEqual(again.groups, {state: frozenset({state}) for state in again.minimum_dfa.states})
        self.assertEqual(original.transitions, original_transitions)

    def test_readable_tables_and_original_tuple_interface(self):
        original = dfa_for_regex("a|b")
        result = minimize_dfa_with_table(original)
        self.assertEqual(minimize_dfa(original), (result.minimum_dfa, result.groups))
        self.assertEqual(distinguishability_table(result), [
            ["Durum", "D0", "D1", "D2", "D3"],
            ["D0", "—", "", "", ""],
            ["D1", "X", "—", "", ""],
            ["D2", "X", "=", "—", ""],
            ["D3", "X", "X", "X", "—"],
        ])
        self.assertEqual(minimization_groups_table(result), [
            ["Minimum DFA durumu", "DFA durum grubu"],
            ["→M0", "{D0}"], ["*M1", "{D1, D2}"], ["M2", "{D3}"],
        ])
        self.assertEqual(dfa_table(result.minimum_dfa, prefix="M"), [
            ["Durum", "a", "b", "c"],
            ["→M0", "M1", "M1", "M2"],
            ["*M1", "M2", "M2", "M2"],
            ["M2", "M2", "M2", "M2"],
        ])

    def test_product_search_returns_epsilon_or_no_witness(self):
        first = dfa_for_regex("a*")
        second = dfa_for_regex("a+")
        self.assertEqual(distinguishing_word(first, second, first.start_state, second.start_state), "")
        self.assertIsNone(distinguishing_word(first, first, first.start_state, first.start_state))


if __name__ == "__main__":
    unittest.main()
