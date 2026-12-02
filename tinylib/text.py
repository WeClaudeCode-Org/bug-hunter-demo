"""Text helpers."""
import re


def slugify(text):
    """Lower-case text and join its words with single hyphens.

    >>> slugify("  Hello, World!  ")
    'hello-world'
    """
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words)


def word_count(text):
    """Count words separated by any whitespace. An empty string has 0 words."""
    return len(text.split())
