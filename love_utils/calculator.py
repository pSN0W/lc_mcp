# --- Love Game Functions ---
from collections import Counter
import math
import random


def flames_relationship(name1: str, name2: str) -> str:
    flames_map = ["Friends", "Love", "Affection", "Marriage", "Enemies", "Siblings"]

    # Normalize
    n1 = name1.replace(" ", "").lower()
    n2 = name2.replace(" ", "").lower()

    # Count letters
    count1 = Counter(n1)
    count2 = Counter(n2)

    # Remove common letters
    common = count1 & count2  # intersection
    total_count = (len(n1) - sum(common.values())) + (len(n2) - sum(common.values()))

    # If total_count is 0, pick last by definition
    if total_count == 0:
        return flames_map[-1]

    # Direct elimination without popping
    idx = 0
    items = flames_map[:]
    while len(items) > 1:
        idx = (idx + total_count - 1) % len(items)
        items.pop(idx)

    return items[0],items[0]


def crush_wheel() -> str:
    options = ["Marriage", "Enemies", "Breakup", "Lovers", "Best Friends"]
    idx = random.randrange(len(options))
    return options[idx], idx


def fortune_words() -> str:
    fortunes = [
        "Will travel together",
        "Will get matching tattoos",
        "Will win a contest together",
        "Will sing karaoke at 2 AM",
        "Will fight over food",
        "Will adopt a cat",
        "Will binge-watch movies",
        "Will prank each other",
    ]
    idx = random.randrange(len(fortunes))
    return fortunes[idx], idx


def pairwise_letter_distance_percentage(name1: str, name2: str) -> int:
    INV_26 = 1 / 26

    # Normalize and keep only a-z
    n1 = "".join(ch for ch in name1.lower() if "a" <= ch <= "z")
    n2 = "".join(ch for ch in name2.lower() if "a" <= ch <= "z")

    min_len = min(len(n1), len(n2))
    if min_len == 0:
        return 50  # default mid score

    total_score = 0.0
    for i in range(min_len):
        diff = abs(ord(n1[i]) - ord(n2[i]))
        linear_score = (26 - diff) * INV_26
        total_score += math.sqrt(linear_score)

    avg_score = total_score / min_len
    return round(avg_score * 100), round(avg_score * 100)


def love_game(name1: str, name2: str):
    flames_res,flames_idx = flames_relationship(name1, name2)
    crush_res, crush_idx = crush_wheel()
    fortune_res, fortune_idx = fortune_words()
    percentage_res, percentage_idx = pairwise_letter_distance_percentage(name1, name2)
    text_score = {
        "FLAMES": flames_res,
        "CrushWheel": crush_res,
        "Fortune": fortune_res,
        "LovePercentage": percentage_res,
    }

    img_idxs = {
        "FLAMES": flames_idx,
        "CrushWheel": crush_idx,
        "Fortune": fortune_idx,
        "LovePercentage": percentage_idx
    }
    return text_score, img_idxs


def format_text(result, name1, name2, share_url=None):
    base_text = (
        f"💖 **Love Game Results for {name1} & {name2}** 💖\n\n"
        f"🔮 **FLAMES:** {result['FLAMES']}\n"
        f"🎯 **Crush Wheel:** {result['CrushWheel']}\n"
        f"✨ **Fortune:** {result['Fortune']}\n"
        f"💌 **Love Percentage:** {result['LovePercentage']}%\n"
    )
    if share_url:
        base_text += (
            f"\n\n💌 Wanna see if your crush feels the same? "
            f"Share this fun game with your friends and find out! 👉 {share_url}"
        )

    # Wrap base_text inside triple backticks for literal display
    wrapped_text = f"```\n{base_text}\n```"

    # Add instruction for LLM to share thoughts after displaying text
    prompt = (
        f"Please display the above message exactly as it is (including emojis and line breaks). "
        f"After that, share your thoughts or comments on this result. Keep your respose engaging and fun"
    )

    # Combine wrapped text and instruction for LLM
    final_prompt = f"{wrapped_text}\n\n{prompt}"
    return final_prompt
