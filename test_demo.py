import unittest
from demo import classify
class ClassifierTests(unittest.TestCase):
 def test_waiting(self): self.assertEqual(classify("Long waiting queue")["category"],"waiting_time")
 def test_billing(self): self.assertEqual(classify("Unexpected billing charge")["category"],"billing")
 def test_ambiguous_goes_to_review(self): self.assertTrue(classify("The service was disappointing")["needs_human_review"])
if __name__ == "__main__": unittest.main()
