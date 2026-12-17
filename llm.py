import time
from pathlib import Path

import anthropic
from dotenv import load_dotenv

from posting import Posting
from storage import load_postings

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-sonnet-5-5"
INPUT_PRICE_PER_MILLION = 2.00
OUTPUT_PRICE_PER_MILLION = 10.00

SENIORITY_LEVELS = {"Junior", "Mid", "Senior", "Lead"}
SYSTEM_ONE_WORD = "You are a job posting analyst. Answer with exactly one word: Junior, Mid, Senior or Lead."
SENIORITY_QUESTION = "What is the seniority level of this job?"

AI_POSTINGS_FILE = Path(__file__).parent / "data" / "ai_postings.json"


def ask_model(system: str, content: str, max_tokens: int = 50, max_attempts: int = 3):
    """Send one message to the model, retrying temporary errors. Return None if all attempts fail."""
    for attempt in range(1, max_attempts + 1):
        try:
            return client.messages.create(
                model=MODEL,
                max_tokens=max_tokens,
                system=system,
                thinking={"type": "between_tools"},
                messages=[
                    {"role": "user", "content": content}
                ],
            )
        except (anthropic.APIConnectionError, anthropic.RateLimitError, anthropic.InternalServerError):
            wait = 2 ** (attempt - 1)
            print(f"Attempt {attempt} failed, waiting {wait} seconds")
            time.sleep(wait)
    return None


def text_of(response) -> str:
    """Return the text of a response, skipping other blocks such as thinking."""
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


def cost_of(response) -> float:
    """Return the cost of a response in USD."""
    input_cost = response.usage.input_tokens / 1_000_000 * INPUT_PRICE_PER_MILLION
    output_cost = response.usage.output_tokens / 1_000_000 * OUTPUT_PRICE_PER_MILLION
    return input_cost + output_cost


def parse_seniority(text: str) -> str:
    """Return a clean seniority level from the model's answer, or 'Unknown' if it is not valid."""
    text_clean = text.strip(" .\n").capitalize()
    if text_clean not in SENIORITY_LEVELS:
        return "Unknown"
    return text_clean


def classify_seniority(posting: Posting) -> tuple[str, float]:
    """Ask the model for the seniority of a posting. Return the level and the cost."""
    response = ask_model(SYSTEM_ONE_WORD, f"{posting.description}\n\n{SENIORITY_QUESTION}")
    if response is None:
        return "Unknown", 0.0
    return parse_seniority(text_of(response)), cost_of(response)


if __name__ == "__main__":
    postings = load_postings(AI_POSTINGS_FILE)
    total_cost = 0.0

    for posting in postings[:5]:
        level, cost = classify_seniority(posting)
        total_cost += cost
        print(f"{posting.title}: {level} (${cost:.6f})")

    print(f"Total cost for 5 postings: ${total_cost:.4f}")