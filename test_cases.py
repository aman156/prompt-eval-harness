# test_cases.py — the evaluation test set

TEST_CASES = [
    {"input": "My card was declined at checkout",        "expected": "billing"},
    {"input": "The app crashes every time I open it",    "expected": "technical"},
    {"input": "What are your business hours?",           "expected": "general"},
    {"input": "I was charged twice this month",          "expected": "billing"},
    {"input": "Password reset link is broken",           "expected": "technical"},
    {"input": "Do you ship to Rajasthan?",               "expected": "general"},
    # --- harder / ambiguous cases ---
    {"input": "I can't log in to pay my bill",           "expected": "technical"},
    {"input": "Your pricing page won't load",            "expected": "technical"},
    {"input": "Refund not received after 10 days",       "expected": "billing"},
]