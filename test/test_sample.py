import unittest

class TestSample(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(1 + 1, 2)

    def test_string(self):
        self.assertEqual("hello".upper(), "HELLO")

    def test_list(self):
        items = [1, 2, 3]
        self.assertIn(2, items)
        self.assertEqual(len(items), 3)

    def test_dictionary(self):
        data = {"name": "agent", "status": "active"}
        self.assertEqual(data["status"], "active")
        self.assertIn("name", data)

if __name__ == "__main__":
    unittest.main()