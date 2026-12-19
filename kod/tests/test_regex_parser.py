"""Elle belirlenmiş postfix beklentileri ve düzenli ifade sözdizimi testleri."""

import unittest

from regex_parser import (
    CONCATENATION,
    insert_concatenation,
    parse_regex,
    to_postfix,
    validate_expression,
)


# Beklenen diziler elle hesaplanmıştır; bir regex motoru kullanılmaz.
REQUIRED_EXAMPLES = (
    ("a", "a"),
    ("ab", "ab·"),
    ("a|b", "ab|"),
    ("(a|b)*abb", "ab|*a·b·b·"),
    ("a(b|c)+a?", "abc|+·a?·"),
    ("(ab|c)*b", "ab·c|*b·"),
    ("((a|b)c)*", "ab|c·*"),
)


class RegexParserTests(unittest.TestCase):
    def assert_invalid_expression(self, expression: str, position: int):
        with self.assertRaises(ValueError) as error:
            parse_regex(expression)
        message = str(error.exception)
        self.assertIn(f"konum {position}:", message.lower())
        self.assertTrue(message.split(":", 1)[1].strip())

    def test_internal_concatenation_symbol(self):
        self.assertEqual(CONCATENATION, "·")

    def test_required_postfix_examples(self):
        for expression, expected in REQUIRED_EXAMPLES:
            with self.subTest(expression=expression):
                self.assertEqual(parse_regex(expression), list(expected))

    def test_operator_precedence_and_left_associativity(self):
        examples = (
            ("a|bc", "abc·|"),
            ("ab|c", "ab·c|"),
            ("a|b|c", "ab|c|"),
            ("abc", "ab·c·"),
            ("ab*", "ab*·"),
            ("(ab)*", "ab·*"),
            ("a|b?c", "ab?c·|"),
        )
        for expression, expected in examples:
            with self.subTest(expression=expression):
                self.assertEqual(parse_regex(expression), list(expected))

    def test_postfix_unary_operators_and_chains(self):
        # Zincirler Bölüm 3'teki biçimsel, soldan uygulanan geçici kararı izler.
        examples = (
            ("a*", "a*"),
            ("b+", "b+"),
            ("c?", "c?"),
            ("(a|b)?", "ab|?"),
            ("a+?", "a+?"),
            ("a**", "a**"),
            ("a?+b", "a?+b·"),
        )
        for expression, expected in examples:
            with self.subTest(expression=expression):
                self.assertEqual(parse_regex(expression), list(expected))

    def test_validation_accepts_well_formed_expressions(self):
        for expression, _ in REQUIRED_EXAMPLES:
            with self.subTest(expression=expression):
                self.assertIsNone(validate_expression(expression))

    def test_implicit_concatenation_token_insertion(self):
        examples = (
            ("a", "a"),
            ("ab", "a·b"),
            ("a(b|c)", "a·(b|c)"),
            ("(a|b)c", "(a|b)·c"),
            ("(a)(b)", "(a)·(b)"),
            ("a*b", "a*·b"),
            ("a?(b|c)", "a?·(b|c)"),
            ("a+?", "a+?"),
            ("a|b", "a|b"),
            ("((a|b)c)*", "((a|b)·c)*"),
        )
        for expression, expected in examples:
            with self.subTest(expression=expression):
                self.assertEqual(insert_concatenation(expression), list(expected))

    def test_shunting_yard_on_explicit_tokens(self):
        examples = (
            ("a·b|c", "ab·c|"),
            ("a|b·c", "abc·|"),
            ("a·(b|c)+·a?", "abc|+·a?·"),
            ("((a|b)·c)*", "ab|c·*"),
        )
        for explicit, expected in examples:
            with self.subTest(explicit=explicit):
                tokens = list(explicit)
                self.assertEqual(to_postfix(tokens), list(expected))

    def test_invalid_characters(self):
        examples = (
            ("d", 1),
            ("A", 1),
            ("a d", 2),
            ("a·b", 2),
            ("ε", 1),
            ("a.b", 2),
            ("[a]", 1),
            ("a\\*", 2),
            ("a-b", 2),
            ("a\t", 2),
            (" a", 1),
            ("a ", 2),
        )
        for expression, position in examples:
            with self.subTest(expression=expression):
                self.assert_invalid_expression(expression, position)

    def test_unbalanced_parentheses(self):
        examples = (("(a", 1), ("a)", 2), ("((a)", 1), ("a(b|c))", 7))
        for expression, position in examples:
            with self.subTest(expression=expression):
                self.assert_invalid_expression(expression, position)

    def test_missing_operands_and_empty_group(self):
        examples = (
            ("|a", 1),
            ("a|", 2),
            ("a||b", 3),
            ("*a", 1),
            ("+a", 1),
            ("?a", 1),
            ("a(|b)", 3),
            ("a(b|)", 5),
            ("()", 2),
            ("a|*", 3),
        )
        for expression, position in examples:
            with self.subTest(expression=expression):
                self.assert_invalid_expression(expression, position)

    def test_empty_regex_is_invalid(self):
        self.assert_invalid_expression("", 1)

    def test_repeated_calls_have_same_output(self):
        expression = "a(b|c)+a?"
        expected = list("abc|+·a?·")
        self.assertEqual(parse_regex(expression), expected)
        self.assertEqual(parse_regex("a"), ["a"])
        self.assertEqual(parse_regex(expression), expected)


if __name__ == "__main__":
    unittest.main()
