import time

import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()
bad_client = anthropic.Anthropic(api_key="not-a-real-key", max_retries=0)

MODEL = "claude-sonnet-5-5"
SYSTEM_ONE_WORD = "You are a job posting analyst. Answer with exactly one word: Junior, Mid, Senior or Lead."

description = """Symbolica is building a new foundation for large-scale AI using structured, interpretable reasoning. We are expanding our team and seeking machine learning research engineers to contribute to the development of our cutting-edge code synthesis and theorem proving models. This is an opportunity to be part of a transformative project and make significant contributions to the field of AI.
Responsibilities:Contribute to the design and implementation of machine learning architectures and algorithms for theorem proving, code synthesis, and text generationScale prototype models up using distributed training techniquesDevelop optimized GPU kernels to maximize model performanceIdentify performance bottlenecks using benchmarking and profiling toolsDesign and implement new mechanisms for model parallelismDesign and execute experiments to guide model development process while making effective use of compute budgetDevelop tools to gain insight into model behavior via fine-grained reporting and visualizationMaintain a deep understanding of current techniques in deep learning. Understand, implement, and improve on methods described in machine learning literatureCollaborate with a team of machine learning researchers and engineers to achieve project goals
Qualifications:Proficiency with Python deep learning libraries such as PyTorch and JAXExperience with distributed training of large scale deep learning modelsFive years of experience in non-academic machine learning engineering roles, or two years with a relevant PhDNice to have: Proficiency with GPU kernel development using CUDA or Triton
In-person in our Bay Area office is preferred, but we will be happy to consider exceptional candidates in other locations.
We offer competitive compensation, including equity, health insurance, and 401k benefits. Salary and equity levels are commensurate with experience and location.
"""

question = "What is the seniority level of this job?"


def text_of(response):
    """Return the text of a response, skipping other blocks such as thinking."""
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""


def ask_seniority(api_client, model=MODEL):
    """Ask the model for the seniority level of the job description."""
    return api_client.messages.create(
        model=model,
        max_tokens=50,
        system=SYSTEM_ONE_WORD,
        thinking={"type": "between_tools"},
        messages=[
            {"role": "user", "content": f"{description}\n\n{question}"}
        ],
    )


def call_with_retry(api_client, max_attempts=3):
    """Ask for the seniority, retrying temporary errors with exponential backoff."""
    for attempt in range(1, max_attempts + 1):
        try:
            return ask_seniority(api_client)
        except (anthropic.APIConnectionError, anthropic.RateLimitError, anthropic.InternalServerError):
            wait = 2 ** (attempt - 1)
            print(f"Attempt {attempt} failed, waiting {wait} seconds")
            time.sleep(wait)
    return None


try:
    response = ask_seniority(bad_client)
    print(text_of(response))
except anthropic.AuthenticationError:
    print("Part A: authentication failed, check your API key")

try:
    response = ask_seniority(client, model="claude-does-not-exist")
    print(text_of(response))
except anthropic.NotFoundError:
    print("Part B: model not found, check the model name")

slow_client = client.with_options(timeout=0.001, max_retries=0)

print("\nPart C with a client that always times out:")
print(call_with_retry(slow_client))

print("\nPart C with the normal client:")
response = call_with_retry(client)
if response is not None:
    print(text_of(response))