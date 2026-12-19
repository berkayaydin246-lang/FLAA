"""Thompson parçaları ve NFA dilinin bağımsız testleri."""

from itertools import product
import unittest

from formatter import nfa_table
from models import ALPHABET, EPSILON, NFA
from regex_parser import parse_regex
from thompson import build_nfa


def accepts_nfa(nfa: NFA, word: str) -> bool:
    """Test amaçlı olarak (durum, okunan sembol sayısı) çiftlerini araştırır."""
    if any(symbol not in nfa.alphabet for symbol in word):
        return False

    pending = [(nfa.start_state, 0)]
    visited = set()
    while pending:
        state, index = pending.pop()
        if (state, index) in visited:
            continue
        visited.add((state, index))

        if index == len(word) and state in nfa.accept_states:
            return True

        # Epsilon geçişi, kelimenin okunan bölümünü değiştirmez.
        for target in nfa.targets(state, EPSILON):
            pending.append((target, index))
        if index < len(word):
            for target in nfa.targets(state, word[index]):
                pending.append((target, index + 1))

    return False


def expected_middle_language(word: str) -> bool:
    """a(b|c)+a? için doğrudan dil koşulu."""
    if not word.startswith("a"):
        return False
    middle = word[1:]
    if middle.endswith("a"):
        middle = middle[:-1]
    return bool(middle) and all(symbol in ("b", "c") for symbol in middle)


def expected_suffix_language(word: str) -> bool:
    """(a|b)*abb için alfabe ve sonek koşulunu denetler."""
    return word.endswith("abb") and all(symbol in ("a", "b") for symbol in word)


def expected_block_language(word: str) -> bool:
    """(ab|c)*b için son b ve önceki ab/c bloklarını denetler."""
    return word.endswith("b") and word[:-1].replace("ab", "").replace("c", "") == ""


def expected_nested_language(word: str) -> bool:
    """((a|b)c)* için art arda gelen ac/bc çiftlerini denetler."""
    return len(word) % 2 == 0 and all(
        word[index] in ("a", "b") and word[index + 1] == "c"
        for index in range(0, len(word), 2)
    )


class ThompsonTests(unittest.TestCase):
    def assert_nfa_invariants(self, nfa: NFA, count: int):
        self.assertEqual(nfa.alphabet, ALPHABET)
        self.assertNotIn(EPSILON, nfa.alphabet)
        self.assertEqual(nfa.state_count, count)
        self.assertEqual(nfa.states, set(range(count)))
        self.assertIn(nfa.start_state, nfa.states)
        self.assertEqual(len(nfa.accept_states), 1)
        self.assertTrue(nfa.accept_states.issubset(nfa.states))

        # Her oluşturulan durum, başlangıçtan grafiğin kenarlarıyla ulaşılabilir.
        reachable = set()
        pending = [nfa.start_state]
        while pending:
            state = pending.pop()
            if state in reachable:
                continue
            reachable.add(state)
            for symbol in (*nfa.alphabet, EPSILON):
                pending.extend(nfa.targets(state, symbol) - reachable)
        self.assertEqual(reachable, nfa.states)

    def assert_structure(self, nfa: NFA, count: int, start: int, end: int, transitions):
        self.assert_nfa_invariants(nfa, count)
        self.assertEqual(nfa.start_state, start)
        self.assertEqual(nfa.accept_states, {end})
        self.assertEqual(nfa.transitions, transitions)

    def assert_words(self, nfa: NFA, accepted, rejected):
        for word in accepted:
            with self.subTest(word=word, expected=True):
                self.assertTrue(accepts_nfa(nfa, word))
        for word in rejected:
            with self.subTest(word=word, expected=False):
                self.assertFalse(accepts_nfa(nfa, word))

    def test_single_symbol(self):
        for symbol in ALPHABET:
            with self.subTest(symbol=symbol):
                nfa = build_nfa([symbol])
                self.assert_structure(nfa, 2, 0, 1, {(0, symbol): {1}})
                rejected = ["", symbol * 2, "d"]
                rejected.extend(other for other in ALPHABET if other != symbol)
                self.assert_words(nfa, [symbol], rejected)

    def test_concatenation(self):
        nfa = build_nfa(list("ab·"))
        self.assert_structure(nfa, 4, 0, 3, {
            (0, "a"): {1},
            (1, EPSILON): {2},
            (2, "b"): {3},
        })
        self.assert_words(nfa, ["ab"], ["", "a", "b", "ba", "abc", "abb"])

    def test_union(self):
        nfa = build_nfa(list("ab|"))
        self.assert_structure(nfa, 6, 4, 5, {
            (0, "a"): {1},
            (2, "b"): {3},
            (4, EPSILON): {0, 2},
            (1, EPSILON): {5},
            (3, EPSILON): {5},
        })
        self.assert_words(nfa, ["a", "b"], ["", "c", "ab", "ba", "aa"])

    def test_kleene_star(self):
        nfa = build_nfa(list("a*"))
        self.assert_structure(nfa, 4, 2, 3, {
            (0, "a"): {1},
            (2, EPSILON): {0, 3},
            (1, EPSILON): {0, 3},
        })
        self.assert_words(nfa, ["", "a", "aa", "aaaa"], ["b", "c", "ab", "ba"])

    def test_plus(self):
        nfa = build_nfa(list("a+"))
        self.assert_structure(nfa, 4, 2, 3, {
            (0, "a"): {1},
            (2, EPSILON): {0},
            (1, EPSILON): {0, 3},
        })
        self.assert_words(nfa, ["a", "aa", "aaaa"], ["", "b", "c", "ab"])

    def test_optional(self):
        nfa = build_nfa(list("a?"))
        self.assert_structure(nfa, 4, 2, 3, {
            (0, "a"): {1},
            (2, EPSILON): {0, 3},
            (1, EPSILON): {3},
        })
        self.assert_words(nfa, ["", "a"], ["aa", "b", "c", "ab"])

    def test_pdf_and_nested_state_counts(self):
        examples = (
            ("(a|b)*abb", 14),
            ("a(b|c)+a?", 14),
            ("(ab|c)*b", 12),
            ("((a|b)c)*", 10),
            ("(a?)*", 6),
            ("(a|b|c)*", 12),
        )
        for expression, count in examples:
            with self.subTest(expression=expression):
                self.assert_nfa_invariants(build_nfa(parse_regex(expression)), count)

    def test_combined_languages_for_all_short_words(self):
        examples = (
            ("(a|b)*abb", expected_suffix_language),
            ("a(b|c)+a?", expected_middle_language),
            ("(ab|c)*b", expected_block_language),
            ("((a|b)c)*", expected_nested_language),
        )
        for expression, expected in examples:
            nfa = build_nfa(parse_regex(expression))
            for length in range(5):
                for symbols in product(ALPHABET, repeat=length):
                    word = "".join(symbols)
                    with self.subTest(expression=expression, word=word):
                        self.assertEqual(accepts_nfa(nfa, word), expected(word))

    def test_combined_longer_examples(self):
        cases = (
            ("(a|b)*abb", ["abb", "bbaabb"], ["ab", "ababbc"]),
            ("a(b|c)+a?", ["ab", "abccba"], ["a", "abaac"]),
            ("(ab|c)*b", ["b", "abcb", "abababb"], ["ab", "acbb"]),
            ("((a|b)c)*", ["", "acbcac"], ["a", "acbcca"]),
        )
        for expression, accepted, rejected in cases:
            with self.subTest(expression=expression):
                self.assert_words(build_nfa(parse_regex(expression)), accepted, rejected)

    def test_nullable_operands_and_epsilon_cycles(self):
        for expression in ("(a?)*", "(a*)+", "a+?", "a**"):
            with self.subTest(expression=expression):
                nfa = build_nfa(parse_regex(expression))
                self.assert_words(nfa, ["", "a", "aaaa"], ["b", "ac", "d"])

    def test_test_simulator_handles_multiple_symbol_targets(self):
        nfa = NFA({0, 1, 2, 3}, 0, {3}, {
            (0, "a"): {1, 2},
            (1, "b"): {3},
            (2, "c"): {3},
        })
        self.assert_words(nfa, ["ab", "ac"], ["", "a", "aa", "ad"])

    def test_deterministic_repeated_builds(self):
        postfix = parse_regex("a(b|c)+a?")
        first = build_nfa(postfix)
        first_table = nfa_table(first)
        build_nfa(["c"])
        second = build_nfa(postfix)

        self.assertEqual(nfa_table(first), first_table)
        self.assertEqual(first, second)
        self.assertIsNot(first.transitions, second.transitions)

    def test_nfa_table_contains_all_states_and_epsilon(self):
        nfa = build_nfa(list("ab|"))
        rows = nfa_table(nfa)
        self.assertEqual(rows[0], ["Durum", "a", "b", "c", "ε"])
        self.assertEqual(len(rows), nfa.state_count + 1)
        self.assertEqual(rows[1], ["q0", "{q1}", "∅", "∅", "∅"])
        self.assertEqual(rows[5], ["→q4", "∅", "∅", "∅", "{q0, q2}"])
        self.assertEqual(rows[6], ["*q5", "∅", "∅", "∅", "∅"])

    def test_invalid_postfix_input(self):
        examples = ([], ["|"], ["*"], ["a", "|"], ["a", "b"], ["a", "d"], ["a", "("])
        for postfix in examples:
            with self.subTest(postfix=postfix):
                with self.assertRaises(ValueError):
                    build_nfa(postfix)


if __name__ == "__main__":
    unittest.main()
