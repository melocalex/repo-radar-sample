"""Utilidades de string."""

def slugify(text):
    # TODO: tratar acentos direito
    return text.lower().replace(" ", "-")


def truncate(text, limit):
    if len(text) <= limit:
        return text
    return text[:limit] + "..."
