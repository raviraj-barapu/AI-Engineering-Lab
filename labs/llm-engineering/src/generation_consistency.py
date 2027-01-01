
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

business_context = """
We are assessing a software delivery portfolio.

Available information:

1. Project Alpha is three weeks behind schedule.
2. Project Beta is on schedule but depends on two key engineers.
3. Project Gamma has recurring defects and delivery-quality concerns.
4. Resource allocation is uneven across projects.
5. Technical ownership and architectural accountability are unclear.
6. Management is concerned about delivery predictability and accountability.

Do not assume any additional project data.
"""

prompt_c = """
Act as a Senior Director responsible for software delivery,
engineering governance and operational performance.

Assess the software delivery portfolio using the supplied
business context.

Evaluate the situation across these dimensions:

1. Delivery predictability and execution.
2. Resource allocation and utilisation.
3. Technical ownership and accountability.
4. Engineering quality and consistency.
5. Delivery governance and management visibility.

Structure your assessment into:

- Executive observations.
- Established facts.
- Potential underlying causes and hypotheses.
- Delivery risks.
- Practical recommendations.
- Implementation priorities and suggested ownership.
- Expected operational impact.
- Additional information required.

Evidence discipline is mandatory:

1. Treat only the supplied information as established facts.
2. Clearly label every inference as a hypothesis.
3. Do not present a possible relationship between two
   problems as an established causal connection.
4. For each significant hypothesis, explain what evidence
   would be required to validate it.
5. Link recommendations to established facts or explicitly
   labelled hypotheses.
6. Do not invent metrics, project details, resource capacity,
   root causes or implementation timelines.
7. Where information is insufficient, state the limitation.

Keep the assessment concise, practical and suitable
for senior management.
"""


def run_test(temperature, repetition):

    print("\n" + "=" * 65)
    print(f"TEMPERATURE: {temperature} | RUN: {repetition}")
    print("=" * 65)

    response = client.models.generate_content(
        model=MODEL,
        contents=business_context + "\n" + prompt_c,
        config=types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=1800,
        ),
    )

    print(response.text)

    print("\n--- USAGE METADATA ---")
    print(response.usage_metadata)


for temperature in [0.2, 0.8]:
    for repetition in range(1, 4):
        run_test(temperature, repetition)
