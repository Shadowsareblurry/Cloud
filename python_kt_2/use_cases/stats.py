import re
from ..core.types import TextStats, SymbolStats, TokensStats
from ..core.tokenize import tokenize_text

def stats(text: str, pos: bool = False) -> TextStats:
    return {
        "tokens": _get_tokens_stats(text),
        "symbols": _get_symbols_stats(text)
    }

def _get_symbols_stats(text: str) -> SymbolStats:
    count_alphas = 0
    count_digits = 0
    count_spaces = 0
    count_punctuation = 0

    for symbol in text:
        if symbol.isalpha():
            count_alphas += 1
        elif symbol.isdigit():
            count_digits += 1
        elif symbol.isspace():
            count_spaces += 1
        else:
            count_punctuation += 1

    total = len(text)

    def calculate_percent(count: int) -> float:
        if total == 0:
            return 0.0
        return round((count / total) * 100, 2)

    return {
        "alphas": {"quantity": count_alphas, "percent": calculate_percent(count_alphas)},
        "digits": {"quantity": count_digits, "percent": calculate_percent(count_digits)},
        "spaces": {"quantity": count_spaces, "percent": calculate_percent(count_spaces)},
        "punctuation": {"quantity": count_punctuation, "percent": calculate_percent(count_punctuation)},
    }

def _get_tokens_stats(text: str) -> TokensStats:
    tokens = tokenize_text(text)
    return {
        "paragraphs": len(list(tokens["paragraphs"])),
        "sentences": len(list(tokens["sentences"])),
        "words": len(list(tokens["words"])),
    }