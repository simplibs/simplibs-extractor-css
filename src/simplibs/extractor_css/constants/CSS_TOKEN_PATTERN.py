import re
from typing import Final


CSS_TOKEN_PATTERN: Final[re.Pattern[str]] = re.compile(r"""\\(?:\r\n|[\s\S])|['"]|/\*|(?<![\w-])url\(""", re.IGNORECASE)
"""What the scanner stops at in plain CSS: a backslash escape, a quote, the start of a block comment, or `url(`."""


_DESIGN_NOTES = """
# CSS_TOKEN_PATTERN — Where Something Interesting Begins

## Purpose
The scanner does not look at every character. It asks this pattern for the
next place where an escape, a string, a comment or an unquoted address may
begin, and jumps there. Everything in between is plain code.

## Escapes
`.a\\'b` holds a quote that opens no string. A backslash is taken together with
the character behind it (both characters of a CRLF line ending).

## `url(`
An unquoted address may contain `//` and `/*` (`url(//cdn.example.com/a.css)`),
and neither is a comment. The pattern finds `url(` so the scanner can skip the
address as a whole. The lookbehind keeps names such as `data-url(` or `curl(`
from being taken for it.

## Case
CSS keywords do not care about case, so `URL(` is found too.
"""
