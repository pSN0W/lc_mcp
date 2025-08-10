from pydantic import BaseModel

class RichToolDescription(BaseModel):
    description: str
    use_when: str
    side_effects: str | None = None


LOVE_GAME_DESCRIPTION = RichToolDescription(
    description=(
        "Play the ultimate love and relationship prediction game combining classic FLAMES, "
        "a randomized crush wheel, fun love fortunes, and compatibility scoring based on "
        "letter distance analysis. Perfect for playful, interactive relationship insights "
        "between any two names or people."
    ),
    use_when=(
        "Use this tool whenever the user requests or talks about any of the following: "
        "- Love score or love percentage\n"
        "- Relationship prediction between two people\n"
        "- FLAMES game\n"
        "- Crush wheel\n"
        "- Fortune about two people\n"
        "- Compatibility test between names\n"
        "love scores, relationship predictions, FLAMES game results, crush wheels, "
        "love fortunes, compatibility tests, romantic compatibility percentages, "
        "relationship games, or any fun, playful love or crush-related questions. "
        "If the user's message includes words like 'love', 'crush', 'relationship', "
        "'compatibility', 'FLAMES', 'fortune', 'match', 'score', or similar romantic themes, "
        "this tool should be triggered."
        "Call this tool whenever the user asks for anything related to love, romance, crushes, relationships, "
        "compatibility, pairing two names, FLAMES, love score/percentage, matchmaking, or fun predictions between people. "
        "Prefer this tool if the prompt contains two names (e.g., 'Alice and Bob') or mentions 'FLAMES', 'love test', "
        "'compatibility test', 'ship', 'soulmate', 'match', 'crush wheel', or 'fortune about two people'."
    ),
    side_effects="Produces entertaining and randomized love game results, including images and text.",
)
