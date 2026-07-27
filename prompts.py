PROMPTS = {
    "v1_basic":"""Classify this support message into billing, technical, or general: {text}""",
    "v2_strict":"""Classify the message in <message> tags.
<message>
{text}
</message>
Reply with exactly one word, lowercase: billing, technical, or general.
No punctuation, no explanation, no other text.""",
    "v3_fewshots":"""You are an expert support-ticket classifier.

Examples:
Message: "My invoice is wrong" -> billing
Message: "The website won't load" -> technical
Message: "Where are you located?" -> general

Classify the message in <message> tags into exactly one category.
<message>
{text}
</message>
Reply with only the lowercase category name: billing, technical, or general."""
}