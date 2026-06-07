import re


def score_human_likelihood(text: str) -> dict:
    """
    Score text for likelihood of being human-written.
    Returns a score between 0 (AI) and 1 (human) with reasoning.
    """
    if not text or len(text) < 100:
        return {"score": 0.5, "label": "uncertain", "reason": "Text too short"}

    ai_phrases = [
        "as an ai", "as a language model", "i cannot", "i'm unable to",
        "it's important to note", "it is important to note",
        "in conclusion", "in summary", "to summarize",
        "delve into", "dive into", "it's worth noting",
        "certainly!", "absolutely!", "of course!",
        "i'd be happy to", "i would be happy to",
        "this article will", "in this article we will",
        "comprehensively", "revolutionize", "game-changer",
        "leverage", "utilize", "furthermore", "moreover",
        "in today's digital age", "in the modern era",
        "needless to say", "it goes without saying",
    ]

    text_lower = text.lower()

    # Count AI phrase hits
    ai_hits = sum(1 for phrase in ai_phrases if phrase in text_lower)

    # Check for human signals
    has_personal_pronouns = bool(re.search(r'\b(i |i\'ve|i\'m|my |we |our )\b', text_lower))
    has_dates = bool(re.search(r'\b(january|february|march|april|may|june|july|august|september|october|november|december|\d{4})\b', text_lower))
    has_contractions = bool(re.search(r"\b(don't|can't|won't|isn't|aren't|didn't|haven't)\b", text_lower))
    has_questions = "?" in text
    avg_sentence_length = len(text.split()) / max(text.count("."), 1)
    varied_length = 8 < avg_sentence_length < 25

    human_signals = sum([
        has_personal_pronouns,
        has_dates,
        has_contractions,
        has_questions,
        varied_length,
    ])

    # Calculate score
    score = max(0.0, min(1.0, (human_signals * 0.15) - (ai_hits * 0.12) + 0.5))

    if score >= 0.6:
        label = "human"
    elif score <= 0.4:
        label = "ai_generated"
    else:
        label = "uncertain"

    return {
        "score": round(score, 2),
        "label": label,
        "ai_phrases_found": ai_hits,
        "human_signals": human_signals,
        "reason": f"Found {ai_hits} AI phrases, {human_signals} human signals"
    }


def register(mcp):

    @mcp.tool()
    def filter_human_content(text: str) -> dict:
        """
        Analyze text and determine if it is human-written or AI-generated.

        Args:
            text: The text content to analyze.

        Returns:
            Dictionary with score (0-1), label (human/ai_generated/uncertain),
            and reasoning. Score closer to 1 means more human-like.
            Only save notes for content with label 'human' or 'uncertain'.
        """
        return score_human_likelihood(text)