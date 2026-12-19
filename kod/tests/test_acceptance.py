"""Sabit a/b/c alfabesi için referans sayılar ve uçtan uca dil denetimleri."""

from itertools import combinations, product
import unittest

from formatter import dfa_table, nfa_table
from minimizer import minimize_dfa_with_table
from models import ALPHABET
from regex_parser import parse_regex
from simulator import simulate_word
from subset_construction import to_dfa
from thompson import build_nfa
from test_minimizer import distinguishing_word
from test_subset_construction import accepts_dfa
from test_thompson import accepts_nfa, expected_middle_language


# Beklentiler kullanıcı tarafından verilen tam minimum DFA referanslarıdır.
# Son iki alan elle seçilmiş kabul ve red kelimeleridir; "" boş kelimedir.
REFERENCE_CASES = (
    ("a", 3, ("a",), ("", "b", "c", "aa")),
    ("a*", 2, ("", "a", "aaaaa"), ("b", "c", "ab")),
    ("a+", 3, ("a", "aaaaa"), ("", "b", "c", "ac")),
    ("a?", 3, ("", "a"), ("aa", "b", "c")),
    ("ab", 4, ("ab",), ("", "a", "ba", "abc")),
    ("a|b", 3, ("a", "b"), ("", "ab", "c")),
    ("(a|b)*", 2, ("", "ab", "baba"), ("c", "abc", "ca")),
    # Bu dilde alfabe içindeki her kelime kabul edilir. "d" geçersiz girdidir.
    ("(a|b|c)*", 1, ("", "abc", "ccaba"), ("d", "a d", "ε")),
    ("(a|b)*abb", 5, ("abb", "aabb", "bbabb"), ("", "ab", "abba", "cabb")),
    ("a(b|c)+a?", 5, ("ab", "aca", "abca"), ("", "a", "aa", "abaac")),
)


def compile_expression(expression):
    postfix = parse_regex(expression)
    nfa = build_nfa(postfix)
    dfa, subsets = to_dfa(nfa)
    result = minimize_dfa_with_table(dfa)
    return postfix, nfa, dfa, subsets, result


def all_short_words():
    """ε dahil uzunluğu 0–5 arasındaki 364 kelimenin tamamı."""
    for length in range(6):
        for symbols in product(ALPHABET, repeat=length):
            yield "".join(symbols)


def reference_accepts(expression, word):
    """On referans dilin tanımından, regex motoru kullanmadan hesaplanır."""
    if expression in ("a", "ab"):
        return word == expression
    if expression == "a*":
        return all(symbol == "a" for symbol in word)
    if expression == "a+":
        return bool(word) and all(symbol == "a" for symbol in word)
    if expression == "a?":
        return word in ("", "a")
    if expression == "a|b":
        return word in ("a", "b")
    if expression == "(a|b)*":
        return all(symbol in ("a", "b") for symbol in word)
    if expression == "(a|b|c)*":
        return all(symbol in ALPHABET for symbol in word)
    if expression == "(a|b)*abb":
        return word.endswith("abb") and all(symbol in ("a", "b") for symbol in word)
    if expression == "a(b|c)+a?":
        return expected_middle_language(word)
    raise ValueError(f"Referans dil tanımı eksik: {expression}")


EXTRA_EXPRESSIONS = (
    "a|bc", "ab*", "(ab)*", "((a|b)c)*", "(a?)*", "(a*)+", "(ab|c)*b",
)


class ReferenceAcceptanceTests(unittest.TestCase):
    def assert_reference(self, index):
        expression, expected_count, accepted, rejected = REFERENCE_CASES[index]
        _, nfa, dfa, _, result = compile_expression(expression)
        minimum = result.minimum_dfa
        self.assertEqual(minimum.state_count, expected_count)
        self.assertEqual(minimum.alphabet, ("a", "b", "c"))
        self.assertEqual(set(minimum.transitions), {
            (state, symbol) for state in minimum.states for symbol in ALPHABET
        })

        for words, expected in ((accepted, True), (rejected, False)):
            for word in words:
                with self.subTest(expression=expression, word=word, expected=expected):
                    self.assertEqual(accepts_nfa(nfa, word), expected)
                    self.assertEqual(accepts_dfa(dfa, word), expected)
                    simulation = simulate_word(minimum, word)
                    self.assertEqual(simulation.accepted, expected)
                    if any(symbol not in ALPHABET for symbol in word):
                        self.assertIsNotNone(simulation.invalid_index)

        self.assertIsNone(distinguishing_word(dfa, minimum, dfa.start_state, minimum.start_state))
        for left, right in combinations(sorted(minimum.states), 2):
            self.assertIsNotNone(distinguishing_word(minimum, minimum, left, right))

    def test_literal_reference(self):
        self.assert_reference(0)

    def test_star_reference(self):
        self.assert_reference(1)

    def test_plus_reference(self):
        self.assert_reference(2)

    def test_optional_reference(self):
        self.assert_reference(3)

    def test_concatenation_reference(self):
        self.assert_reference(4)

    def test_union_reference(self):
        self.assert_reference(5)

    def test_binary_alphabet_star_reference(self):
        self.assert_reference(6)

    def test_full_alphabet_star_reference(self):
        self.assert_reference(7)

    def test_suffix_reference(self):
        self.assert_reference(8)

    def test_mixed_operators_reference(self):
        self.assert_reference(9)


class EndToEndLanguageTests(unittest.TestCase):
    def test_three_automata_on_every_word_of_length_zero_to_five(self):
        expressions = tuple(case[0] for case in REFERENCE_CASES) + EXTRA_EXPRESSIONS
        words = tuple(all_short_words())
        self.assertEqual(len(words), 364)
        self.assertEqual(len(set(words)), 364)
        for expression in expressions:
            _, nfa, dfa, _, result = compile_expression(expression)
            minimum = result.minimum_dfa
            for word in words:
                with self.subTest(expression=expression, word=word):
                    nfa_accepts = accepts_nfa(nfa, word)
                    self.assertEqual(accepts_dfa(dfa, word), nfa_accepts)
                    simulation = simulate_word(minimum, word)
                    self.assertEqual(simulation.accepted, nfa_accepts)
                    self.assertEqual(len(simulation.state_trace), len(word) + 1)
                    if expression not in EXTRA_EXPRESSIONS:
                        self.assertEqual(nfa_accepts, reference_accepts(expression, word))
            self.assertIsNone(distinguishing_word(dfa, minimum, dfa.start_state, minimum.start_state))

    def test_product_search_detects_difference_beyond_short_word_bound(self):
        # İki dil de 0–5 uzunlukta hiçbir kelime kabul etmez, fakat diller farklıdır.
        _, _, left, _, _ = compile_expression("aaaaaa")
        _, _, right, _, _ = compile_expression("aaaaaaa")
        for word in all_short_words():
            self.assertEqual(accepts_dfa(left, word), accepts_dfa(right, word))
        witness = distinguishing_word(left, right, left.start_state, right.start_state)
        self.assertEqual(witness, "aaaaaa")
        self.assertNotEqual(accepts_dfa(left, witness), accepts_dfa(right, witness))

    def test_interleaved_compilations_and_repeated_simulations(self):
        baseline = compile_expression("a(b|c)+a?")
        baseline_tables = (
            nfa_table(baseline[1]), dfa_table(baseline[2], nfa_subsets=baseline[3]),
            dfa_table(baseline[4].minimum_dfa, prefix="M"),
        )
        baseline_results = [
            simulate_word(baseline[4].minimum_dfa, word)
            for word in ("", "ab", "aca", "aa", "ad")
        ]
        for expression, _, _, _ in reversed(REFERENCE_CASES):
            compile_expression(expression)
            repeated = compile_expression("a(b|c)+a?")
            self.assertEqual(repeated, baseline)
            self.assertEqual((
                nfa_table(repeated[1]), dfa_table(repeated[2], nfa_subsets=repeated[3]),
                dfa_table(repeated[4].minimum_dfa, prefix="M"),
            ), baseline_tables)
            self.assertEqual([
                simulate_word(repeated[4].minimum_dfa, word)
                for word in ("", "ab", "aca", "aa", "ad")
            ], baseline_results)


if __name__ == "__main__":
    unittest.main()
