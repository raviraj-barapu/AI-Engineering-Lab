
import json
import os
import time

from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import ValidationError

from ticket_schema import GeminiSupportTicket, SupportTicket


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "golden_support_tickets_v1.1.json"
)

RESULTS_DIR = PROJECT_ROOT / "results"

MODEL = "gemini-3.5-flash-lite"
TEMPERATURE = 0.2

REQUEST_INTERVAL = 5
MAX_ATTEMPTS = 3

ATTRIBUTES = [
    "category",
    "priority",
    "sentiment",
    "requires_human_review",
]
PROMPT_VERSION = "support-ticket-prompt-v2"


# --------------------------------------------------
# 2. CREATE RUN IDENTIFIER
# --------------------------------------------------

run_id = datetime.now(timezone.utc).strftime(
    "run_%Y%m%d_%H%M%S"
)

print(f"Run ID: {run_id}")


# --------------------------------------------------
# 3. LOAD GOLDEN DATASET
# --------------------------------------------------

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

cases = dataset["cases"]

print(f"Dataset version: {dataset['dataset_version']}")
print(f"Total test cases: {len(cases)}")


# --------------------------------------------------
# 4. GEMINI API CALL WITH CONTROLLED RETRIES
# --------------------------------------------------


def generate_ticket(message):

    prompt = f"""
    You are an enterprise customer support ticket classifier.

    Your task is to classify the customer support message
    into the predefined structured fields.

    1. PRIORITY CLASSIFICATION

    Low:
    - General enquiries and routine administrative requests.
    - Minor or occasional inconvenience with limited impact.
    - Routine account closure and project access requests.

    Medium:
    - Material functional defects affecting an individual workflow.
    - Issues that remain unresolved despite a temporary workaround.
    - Account access problems requiring resolution.
    - Account lockouts following repeated failed login attempts,
      when there are no additional suspicious indicators.

    High:
    - Critical service disruption affecting business operations.
    - Significant financial impact.
    - Credible indicators of account compromise.
    - Urgent business-critical blockage.

    2. HUMAN REVIEW CLASSIFICATION

    - Routine account recovery does not automatically require
      human review.
    - Repeated failed login attempts alone do not automatically
      require human review.
    - Require human review when additional suspicious indicators
      suggest possible account compromise, such as unfamiliar
      logins combined with unexpected account changes.
    - Consider significant unresolved financial disputes and
      serious service disruptions for human review.
    - Do not escalate routine account closure or project access
      requests by default.

    3. SENTIMENT CLASSIFICATION

    - Positive: Explicit satisfaction, appreciation or positive
      feedback.
    - Neutral: Factual reporting or requests without expressed
      emotional sentiment.
    - Negative: Explicit dissatisfaction, frustration or
      disappointment.

    4. GENERAL CLASSIFICATION RULES

    - Use only information provided in the customer message.
    - Do not invent customer information, events or circumstances.
    - Do not confuse priority with sentiment.
    - Do not assume that every technical or account issue
      requires human review.
    - Use the predefined category and priority values.
    - Return all mandatory fields in the required JSON structure.

    Customer message:
    {message}
    """

    for attempt in range(1, MAX_ATTEMPTS + 1):

        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=GeminiSupportTicket,
                    temperature=TEMPERATURE,
                ),
            )

            if not response.text or not response.text.strip():
                return None, "EMPTY_RESPONSE", "No usable response text"

            return response.text, "SUCCESS", None

        except errors.APIError as error:

            status_code = getattr(error, "code", None)

            if status_code not in (429, 503):
                return None, "API_ERROR", str(error)

            if attempt == MAX_ATTEMPTS:
                return None, "API_ERROR", str(error)

            if status_code == 429:
                wait_time = 25
            else:
                wait_time = 10 * (2 ** (attempt - 1))

            print(
                f"Temporary API error {status_code}. "
                f"Retry {attempt}/{MAX_ATTEMPTS - 1} "
                f"after {wait_time} seconds."
            )

            time.sleep(wait_time)

    return None, "API_ERROR", "Maximum retry attempts reached"



# --------------------------------------------------
# 5. EVALUATE EACH CASE
# --------------------------------------------------

results = []

for index, case in enumerate(cases):

    case_id = case["id"]
    message = case["message"]
    expected = case["expected"]

    print(f"\nProcessing {case_id}...")

    raw_response, status, error_message = generate_ticket(message)

    record = {
        "case_id": case_id,
        "status": status,
        "expected": expected,
        "predicted": None,
        "attribute_results": {},
        "exact_match": None,
        "error": error_message,
    }

    if status == "SUCCESS":

        try:
            ticket = SupportTicket.model_validate_json(raw_response)

            predicted = ticket.model_dump(mode="json")

            record["predicted"] = predicted

            exact_match = True

            for attribute in ATTRIBUTES:

                is_correct = (
                    predicted[attribute] == expected[attribute]
                )

                record["attribute_results"][attribute] = is_correct

                if not is_correct:
                    exact_match = False

            record["exact_match"] = exact_match

        except ValidationError as error:

            record["status"] = "VALIDATION_ERROR"
            record["error"] = str(error)

    results.append(record)

    print(f"{case_id}: {record['status']}")

    # Wait between cases to control request frequency.
    if index < len(cases) - 1:
        time.sleep(REQUEST_INTERVAL)


# --------------------------------------------------
# 6. CALCULATE EVALUATION METRICS
# --------------------------------------------------

total_cases = len(cases)

successful_records = [
    record
    for record in results
    if record["status"] == "SUCCESS"
]

successful_count = len(successful_records)
failed_count = total_cases - successful_count

metrics = {
    "total_cases": total_cases,
    "successful_predictions": successful_count,
    "failed_predictions": failed_count,
    "coverage_percentage": (
        successful_count / total_cases * 100
    ),
    "attribute_accuracy": {},
    "exact_match_accuracy": None,
}

for attribute in ATTRIBUTES:

    correct_count = sum(
        1
        for record in successful_records
        if record["attribute_results"][attribute]
    )

    accuracy = (
        correct_count / successful_count * 100
        if successful_count else None
    )

    metrics["attribute_accuracy"][attribute] = {
        "correct": correct_count,
        "evaluated": successful_count,
        "accuracy_percentage": accuracy,
    }

exact_matches = sum(
    1
    for record in successful_records
    if record["exact_match"]
)

metrics["exact_match_accuracy"] = {
    "correct": exact_matches,
    "evaluated": successful_count,
    "accuracy_percentage": (
        exact_matches / successful_count * 100
        if successful_count else None
    ),
}


# --------------------------------------------------
# 7. SAVE EXECUTION RESULTS
# --------------------------------------------------

RESULTS_DIR.mkdir(parents=True, exist_ok=True)

execution_record = {
    "run_id": run_id,
    "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    "dataset_version": dataset["dataset_version"],
    "model": MODEL,
    "temperature": TEMPERATURE,
    "request_interval_seconds": REQUEST_INTERVAL,
    "max_attempts": MAX_ATTEMPTS,
    "metrics": metrics,
    "results": results,
    "prompt_version": PROMPT_VERSION,
}

output_path = RESULTS_DIR / f"{run_id}.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(execution_record, file, indent=4)


# --------------------------------------------------
# 8. DISPLAY SUMMARY
# --------------------------------------------------

print("\n========== EVALUATION SUMMARY ==========")

print(f"Total cases: {total_cases}")
print(f"Successful predictions: {successful_count}")
print(f"Failed predictions: {failed_count}")

print(
    f"Valid prediction coverage: "
    f"{metrics['coverage_percentage']:.2f}%"
)

print("\n--- ATTRIBUTE ACCURACY ---")

for attribute, result in metrics["attribute_accuracy"].items():

    accuracy = result["accuracy_percentage"]

    if accuracy is None:
        print(f"{attribute}: No successful predictions")
    else:
        print(
            f"{attribute}: "
            f"{result['correct']}/{result['evaluated']} "
            f"({accuracy:.2f}%)"
        )

exact = metrics["exact_match_accuracy"]

if exact["accuracy_percentage"] is not None:
    print(
        f"\nExact-match accuracy: "
        f"{exact['correct']}/{exact['evaluated']} "
        f"({exact['accuracy_percentage']:.2f}%)"
    )
else:
    print("\nExact-match accuracy: Not available")

print(f"\nResults saved to: {output_path}")
