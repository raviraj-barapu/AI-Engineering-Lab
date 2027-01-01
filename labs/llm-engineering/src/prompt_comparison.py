
import os

from dotenv import load_dotenv
from google import genai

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

prompt_a = """
Assess the software project delivery situation
and recommend improvements.
"""

prompt_b = """
Act as a Senior Director responsible for software delivery,
engineering governance and operational performance.

Assess the situation across these dimensions:

1. Delivery predictability and execution.
2. Resource allocation and utilisation.
3. Technical ownership and accountability.
4. Engineering quality and consistency.
5. Delivery governance and management visibility.

Provide a structured assessment covering:

- Executive-level observations.
- Potential underlying causes and delivery risks.
- Practical recommendations.
- Implementation priorities and suggested ownership.
- Expected operational and business impact.

Keep recommendations concise and actionable.
Avoid unrealistic targets and unsupported assumptions.

Clearly distinguish established facts from potential causes.
Where information is insufficient, identify the additional
data required rather than inventing conclusions.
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


def run_prompt(prompt_name, prompt):
    print(f"\n{'=' * 60}")
    print(f"RUNNING: {prompt_name}")
    print(f"{'=' * 60}")

    response = client.models.generate_content(
        model=MODEL,
        contents=business_context + "\n" + prompt,
    )

    print(response.text)

    print("\n--- USAGE METADATA ---")
    print(response.usage_metadata)


#run_prompt("PROMPT A - BASIC", prompt_a)

#run_prompt("PROMPT B - STRUCTURED", prompt_b)

run_prompt("PROMPT C - EVIDENCE-BASED", prompt_c)
