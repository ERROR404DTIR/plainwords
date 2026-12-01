import unittest
from main import analyze_text,syllable_count

class ReadabilityTests(unittest.TestCase):
    def test_basic_metrics(self):
        r=analyze_text("The cat sat. The dog ran.")
        self.assertEqual((r["words"],r["sentences"]),(6,2))
    def test_syllables(self):
        self.assertEqual(syllable_count("table"),2)
        self.assertEqual(syllable_count("strength"),1)
    def test_empty_text(self):
        with self.assertRaises(ValueError): analyze_text("   ")
if __name__=="__main__": unittest.main()
