import unittest

from tinylib import chunks, dedupe, flatten, mean, median, slugify, word_count


class TinylibTests(unittest.TestCase):
    def test_chunks_even(self):
        self.assertEqual(chunks([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_dedupe(self):
        self.assertEqual(dedupe([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_flatten(self):
        self.assertEqual(flatten([[1, 2], [], [3]]), [1, 2, 3])

    def test_slugify(self):
        self.assertEqual(slugify("  Hello, World!  "), "hello-world")

    def test_word_count(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(word_count("a  b\tc"), 3)

    def test_stats(self):
        self.assertEqual(mean([1, 2, 3]), 2)
        self.assertEqual(median([3, 1, 2]), 2)
        self.assertEqual(median([4, 1, 3, 2]), 2.5)


if __name__ == "__main__":
    unittest.main()
