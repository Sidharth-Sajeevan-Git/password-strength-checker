import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from password_checker.checker import (
    check_criteria,
    calc_entropy,
    crack_time,
    score_password,
    analyze,
)


class TestCheckCriteria(unittest.TestCase):

    def test_all_criteria_pass(self):
        result = check_criteria("V3ryStr0ng!Pass#99")
        self.assertTrue(all(passed for passed, _ in result.values()))

    def test_length_fails_short(self):
        result = check_criteria("Short1!")
        self.assertFalse(result["length"][0])

    def test_length_passes(self):
        result = check_criteria("LongEnoughPass1!")
        self.assertTrue(result["length"][0])

    def test_no_uppercase(self):
        result = check_criteria("alllowercase1!")
        self.assertFalse(result["uppercase"][0])

    def test_no_digit(self):
        result = check_criteria("NoDigitsHere!!")
        self.assertFalse(result["digit"][0])

    def test_no_symbol(self):
        result = check_criteria("NoSymbolsHere1")
        self.assertFalse(result["symbol"][0])

    def test_repeated_chars_fail(self):
        result = check_criteria("aaabbbccc")
        self.assertFalse(result["no_repeat"][0])

    def test_no_repeated_chars_pass(self):
        result = check_criteria("AbCdEfGhIj1!")
        self.assertTrue(result["no_repeat"][0])


class TestCalcEntropy(unittest.TestCase):

    def test_only_lowercase(self):
        entropy = calc_entropy("abcdef")
        self.assertAlmostEqual(entropy, round(6 * __import__("math").log2(26), 1))

    def test_mixed_chars_higher_entropy(self):
        low  = calc_entropy("abcdefgh")
        high = calc_entropy("aB3!efgH")
        self.assertGreater(high, low)

    def test_empty_password(self):
        self.assertEqual(calc_entropy(""), 0.0)


class TestCrackTime(unittest.TestCase):

    def test_low_entropy_instant(self):
        self.assertEqual(crack_time(0), "Instant")

    def test_very_high_entropy(self):
        result = crack_time(200)
        self.assertIn("Centur", result)

    def test_moderate_entropy(self):
        result = crack_time(40)
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)


class TestScorePassword(unittest.TestCase):

    def test_common_password_scores_1(self):
        criteria = check_criteria("password")
        self.assertEqual(score_password("password", criteria), 1)

    def test_very_short_scores_1(self):
        criteria = check_criteria("ab")
        self.assertEqual(score_password("ab", criteria), 1)

    def test_strong_password_scores_high(self):
        pw = "V3ryStr0ng!Pass#99"
        criteria = check_criteria(pw)
        self.assertGreaterEqual(score_password(pw, criteria), 4)

    def test_score_range(self):
        for pw in ["abc", "abcdefgh", "Abcdefgh1", "Abcdefgh1!", "Abcdefgh1!Long#"]:
            criteria = check_criteria(pw)
            score = score_password(pw, criteria)
            self.assertIn(score, range(1, 6))


class TestAnalyze(unittest.TestCase):

    def test_returns_all_keys(self):
        result = analyze("TestPass1!")
        for key in ["score", "entropy", "crack_time", "criteria", "length"]:
            self.assertIn(key, result)

    def test_length_matches(self):
        pw = "Hello123!"
        result = analyze(pw)
        self.assertEqual(result["length"], len(pw))


if __name__ == "__main__":
    unittest.main()