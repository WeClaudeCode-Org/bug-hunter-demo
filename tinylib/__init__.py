"""tinylib: small list and text helpers."""
from .lists import chunks, dedupe, flatten
from .text import slugify, word_count
from .stats import mean, median

__all__ = ["chunks", "dedupe", "flatten", "slugify", "word_count", "mean", "median"]
