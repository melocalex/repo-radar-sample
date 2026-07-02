"""Utilidades numericas."""

def safe_divide(a, b):
    # TODO: decidir o que fazer com divisao por zero
    if b == 0:
        return None
    return a / b


def percentage(part, whole):
    return safe_divide(part, whole) * 100 if whole else 0
