import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

MODEL = "claude-sonnet-5-5"
SYSTEM_ONE_WORD = "You are a job posting analyst. Answer with exactly one word: Junior, Mid, Senior or Lead."
INPUT_PRICE_PER_MILLION = 2.00
OUTPUT_PRICE_PER_MILLION = 10.00


def cost_of(response):
    """Return the cost of a response in USD."""
    input_cost = response.usage.input_tokens / 1_000_000 * INPUT_PRICE_PER_MILLION
    output_cost = response.usage.output_tokens / 1_000_000 * OUTPUT_PRICE_PER_MILLION
    return input_cost + output_cost

def text_of(response):
    """Return the text of a response, skipping other blocks such as thinking."""
    for block in response.content:
        if block.type == "text":
            return block.text
    return ""



description = """Symbolica is building a new foundation for large-scale AI using structured, interpretable reasoning. We are expanding our team and seeking machine learning research engineers to contribute to the development of our cutting-edge code synthesis and theorem proving models. This is an opportunity to be part of a transformative project and make significant contributions to the field of AI.
Responsibilities:Contribute to the design and implementation of machine learning architectures and algorithms for theorem proving, code synthesis, and text generationScale prototype models up using distributed training techniquesDevelop optimized GPU kernels to maximize model performanceIdentify performance bottlenecks using benchmarking and profiling toolsDesign and implement new mechanisms for model parallelismDesign and execute experiments to guide model development process while making effective use of compute budgetDevelop tools to gain insight into model behavior via fine-grained reporting and visualizationMaintain a deep understanding of current techniques in deep learning. Understand, implement, and improve on methods described in machine learning literatureCollaborate with a team of machine learning researchers and engineers to achieve project goals
Qualifications:Proficiency with Python deep learning libraries such as PyTorch and JAXExperience with distributed training of large scale deep learning modelsFive years of experience in non-academic machine learning engineering roles, or two years with a relevant PhDNice to have: Proficiency with GPU kernel development using CUDA or Triton
In-person in our Bay Area office is preferred, but we will be happy to consider exceptional candidates in other locations.
We offer competitive compensation, including equity, health insurance, and 401k benefits. Salary and equity levels are commensurate with experience and location.
"""

question = "What is the seniority level of this job?"


response = client.messages.create(
    model=MODEL,
    max_tokens=50,
    system=SYSTEM_ONE_WORD,
    messages=[
        {"role": "user", "content": f"{description}\n\n{question}"}
    ],
)

print(text_of(response))


response_no_thinking = client.messages.create(
    model=MODEL,
    max_tokens=50,
    system=SYSTEM_ONE_WORD,
    thinking={"type": "between_tools"},
    messages=[
        {"role": "user", "content": f"{description}\n\n{question}"}
    ],
)
print(text_of(response_no_thinking))


print(f"\nFirst call input tokens: {response.usage.input_tokens}")
print(f"\nFirst call output tokens: {response.usage.output_tokens}")
print(f"\nSecond call input tokens: {response_no_thinking.usage.input_tokens}")
print(f"\nSecond call output tokens: {response_no_thinking.usage.output_tokens}")


total_cost = 0

for i in range(3):
    response_loop = client.messages.create(
        model=MODEL,
        max_tokens=50,
        system=SYSTEM_ONE_WORD,
        thinking={"type": "between_tools"},
        messages=[
            {"role": "user", "content": f"{description}\n\n{question}"}
        ],
    )
    total_cost += cost_of(response_loop)
    print(f"Call {i + 1}: {text_of(response_loop)}")

print(f"Total cost of 3 calls: ${total_cost:.6f}")
