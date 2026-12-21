import re


def slugify(value: str) -> str:
    """Return a lowercase slug containing ASCII letters, digits and hyphens."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")

    slug = re.sub(r"[^A-Za-z0-9]+", "-", value).strip("-").lower()
    if not slug:
        raise ValueError("value must contain an ASCII letter or digit")

    return slug
