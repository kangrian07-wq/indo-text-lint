import unittest

from indo_text_lint import lint, score

STIFF = ("Aplikasi ini memungkinkan pengguna untuk melakukan pengelolaan "
         "terhadap data mereka. Hal ini dikarenakan sistem adalah merupakan "
         "salah satu dari yang terbaik pada saat ini.")
NATURAL = "Aplikasi ini membantu pengguna mengelola datanya dengan efisien."


class TestIndoTextLint(unittest.TestCase):
    def test_flags_stiff_text(self):
        findings = lint(STIFF)
        self.assertGreaterEqual(len(findings), 4)
        matches = " ".join(f["match"].lower() for f in findings)
        self.assertIn("adalah merupakan", matches)
        self.assertIn("dikarenakan", matches)

    def test_natural_text_is_clean(self):
        self.assertEqual(lint(NATURAL), [])
        self.assertEqual(score(NATURAL, []), 100)

    def test_line_numbers(self):
        findings = lint("Baris bersih.\nIni dikarenakan hujan.")
        self.assertEqual(findings[0]["line"], 2)


if __name__ == "__main__":
    unittest.main()
