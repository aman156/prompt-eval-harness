def score_exact_match(actual:str, expected:str) -> bool:
    return actual.strip().lower() == expected.strip().lower()

def score_contains(actual:str, expected:str) -> bool:
    return expected.strip().lower() in actual.strip().lower()

SCORERS = {
    "exact" : score_exact_match,
    "contains" : score_contains
}
