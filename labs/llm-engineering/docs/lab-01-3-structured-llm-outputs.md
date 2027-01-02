# Lab 01.3 — Structured LLM Outputs

**Status:** In Progress
**Validation status:** Technical implementation and initial knowledge checks completed; mutual completion review pending
**Domain:** LLM Engineering
**Difficulty:** Intermediate
**Scenario:** Support Ticket Intelligence

## 1. Objective

Build and evaluate an LLM-powered support-ticket classifier that returns structured JSON, validates the response against an application-level contract, and measures classification performance against a fixed synthetic dataset.

The lab explores the distinction between valid JSON, schema-conforming output, semantically correct output, and output aligned with an agreed business policy. Successful schema validation does not establish factual or operational correctness.

## 2. Learning outcomes

The lab covered:

1. JSON structure and schema fundamentals.
2. Prompt-based structured generation.
3. Gemini schema-constrained generation.
4. Pydantic application-level validation.
5. Handling API errors, empty responses, and validation failures.
6. Golden-dataset design and reference labels.
7. Attribute-level accuracy, exact-match accuracy, and execution coverage.
8. Error analysis and business-policy alignment.
9. Preserving run-level evidence for comparison.

## 3. Implementation

### 3.1 Application schema

The application uses Pydantic models and enumerations to constrain the ticket fields.

Evaluated classification attributes:

- `category`: Billing, Technical, Account.
- `priority`: Low, Medium, High.
- `sentiment`: Positive, Neutral, Negative.
- `requires_human_review`: Boolean.

The application also requires `customer_name` and `summary`.

A separate Gemini response model is used for provider-side structured generation because the strict Pydantic model configuration was not accepted directly by the Gemini API. The generated response is independently validated using the strict application model.

### 3.2 Validation layers

| Layer | What it establishes | What it does not establish |
|---|---|---|
| JSON parsing | The response is valid JSON | That fields or values are correct |
| Schema validation | Fields and values satisfy the contract | That the interpretation is factually correct |
| Business evaluation | Predictions agree with reference labels | That the reference labels are valid |

### 3.3 Error handling

The evaluator handles API errors, empty responses, and Pydantic validation errors. It applies request pacing and bounded retries for selected temporary API errors. Failed requests are reported separately from classification accuracy.

## 4. Evaluation design

### 4.1 Dataset

The experiment uses a synthetic golden dataset containing 20 support-ticket cases with expected labels for category, priority, sentiment, and human-review requirement.

The initial dataset was identified as version 1.0. During the second run, the GT009 expected priority was changed from Medium to Low, but the saved Run 02 metadata still reports dataset version 1.0. This is a dataset-versioning inconsistency.

**Important:** Do not treat the Run 01 and Run 02 priority scores as a strictly like-for-like comparison until the dataset artifact and its version metadata are reconciled. The expected label for GT009 differs between the two saved execution records.

### 4.2 Evaluation metrics

- **Attribute accuracy:** Correct predictions for an individual field divided by successfully evaluated cases.
- **Exact-match accuracy:** Cases where all four classification attributes are correct divided by successfully evaluated cases.
- **Execution coverage:** Successfully evaluated cases divided by all dataset cases.

API failures are not classification errors because no usable classification was returned. They are reported separately through execution coverage.

## 5. Experiment results

### 5.1 Run 01 — Initial baseline

| Property | Value |
|---|---|
| Run ID | `run_20270102_101526` |
| Dataset metadata | 1.0 |
| Model | `gemini-3.5-flash-lite` |
| Temperature | 0.2 |
| Successful predictions | 20/20 |
| Execution coverage | 100% |

| Metric | Result |
|---|---:|
| Category accuracy | 95% (19/20) |
| Priority accuracy | 75% (15/20) |
| Sentiment accuracy | 80% (16/20) |
| Human-review accuracy | 75% (15/20) |
| Exact-match accuracy | 65% (13/20) |

### 5.2 Run 02 — Revised prompt

| Property | Value |
|---|---|
| Run ID | `run_20270102_104457` |
| Dataset metadata | 1.0 |
| Prompt version | `support-ticket-prompt-v2` |
| Model | `gemini-3.5-flash-lite` |
| Temperature | 0.2 |
| Successful predictions | 20/20 |
| Execution coverage | 100% |

| Metric | Result |
|---|---:|
| Category accuracy | 100% (20/20) |
| Priority accuracy | 90% (18/20) |
| Sentiment accuracy | 45% (9/20) |
| Human-review accuracy | 95% (19/20) |
| Exact-match accuracy | 40% (8/20) |

### 5.3 Observed differences

| Metric | Run 01 | Run 02 | Difference |
|---|---:|---:|---:|
| Category | 95% | 100% | +5 percentage points |
| Priority | 75% | 90% | +15 percentage points |
| Sentiment | 80% | 45% | -35 percentage points |
| Human review | 75% | 95% | +20 percentage points |
| Exact match | 65% | 40% | -25 percentage points |
| Coverage | 100% | 100% | 0 percentage points |

These are descriptive differences between two executions, not proof that the prompt alone caused the changes. The prompt changed, and the expected priority label for GT009 also changed between the saved run records. The sentiment definitions and golden labels also contain a policy-alignment issue described below.

## 6. Error analysis and policy findings

### 6.1 Priority

The initial review identified disagreements involving occasional performance degradation, a functional defect with a workaround, account lockout after repeated failed logins, routine project access, and account closure.

The agreed experimental policy distinguishes:

- **Low:** Routine enquiries and administrative requests, minor or occasional inconvenience with limited impact, routine project access, and account closure.
- **Medium:** Material functional defects affecting an individual workflow, unresolved issues despite a temporary workaround, and account-access problems requiring resolution.
- **High:** Critical service disruption, significant financial impact, credible indicators of account compromise, or urgent business-critical blockage.

The GT009 expected priority was changed from Medium to Low in the second run's recorded expected labels. The dataset metadata was not updated from 1.0, so the version discrepancy must be corrected before treating the comparison as controlled.

### 6.2 Human review

The agreed policy is that repeated failed login attempts alone do not automatically require human review. Additional suspicious indicators, such as an unfamiliar login combined with unexpected account changes, can justify escalation.

The second run achieved 95% human-review accuracy. This is encouraging for this small synthetic dataset, but does not establish production readiness.

### 6.3 Sentiment

The revised prompt defined:

- **Positive:** Explicit satisfaction, appreciation, or positive feedback.
- **Neutral:** Factual reporting or requests without expressed emotional sentiment.
- **Negative:** Explicit dissatisfaction, frustration, or disappointment.

However, several golden labels classify objectively undesirable experiences as Negative even when the customer message does not explicitly express an emotion. Run 02 consequently predicted Neutral for many cases whose reference label was Negative.

This exposes a mismatch between the prompt's sentiment definition and the dataset's expected labels. The 45% score should therefore be interpreted as disagreement with the current reference labels, not as an isolated measurement of general sentiment capability.

The lab intentionally avoids repeatedly changing labels to improve the score. A future dataset revision should define the sentiment policy first, review all affected labels consistently, and preserve earlier dataset versions.

## 7. Engineering lessons

1. Valid JSON is not necessarily valid application data.
2. Schema compliance does not guarantee factual or business correctness.
3. Provider-side structured generation and application-side validation serve different purposes.
4. API availability and classification quality are separate measurements.
5. Exact-match accuracy can be substantially lower than individual attribute accuracy.
6. Golden-dataset quality is fundamental to meaningful evaluation.
7. A high benchmark score does not establish enterprise reliability if the benchmark conflicts with business policy.
8. Changes to prompts, schemas, model settings, or reference labels must be versioned.
9. Comparisons must use the same cases and the same reference labels to support a like-for-like conclusion.
10. Error analysis should precede prompt optimisation.

## 8. Limitations

- The dataset contains only 20 synthetic cases.
- The results represent two executions of one model at one temperature.
- The two runs are not a clean prompt-only comparison because the GT009 expected priority differs between the saved records.
- The sentiment prompt and reference-label definitions are not fully aligned.
- Two runs do not establish statistical significance or generalisation.
- The experiment does not verify customer identity or ticket claims against external enterprise systems.
- No production latency, cost, throughput, security, or real-world operational evaluation was performed.

## 9. Future extensions

- Reconcile and version the golden dataset correctly.
- Establish a consistent sentiment policy and review reference labels.
- Add a run-comparison utility that checks dataset version, case IDs, prompt version, model, and configuration before comparing metrics.
- Add confusion matrices and precision/recall for relevant classes.
- Expand the dataset with reviewed edge cases and class-balanced examples.
- Evaluate the classifier against business impact and human-review outcomes, not accuracy alone.

## 10. Completion checklist

- [x] JSON and schema fundamentals explored.
- [x] Gemini structured generation implemented.
- [x] Pydantic application validation implemented.
- [x] API, empty-response, and validation failure paths tested.
- [x] Initial 20-case evaluation executed.
- [x] Run-level results persisted as JSON.
- [x] Second prompt execution completed.
- [x] Initial error analysis and policy review conducted.
- [ ] Dataset version discrepancy reconciled and documented in the repository.
- [ ] Evaluation runner metadata and comparison safeguards reviewed.
- [ ] Final documentation reviewed and committed.
- [ ] Mutual completion review passed.

**Current status: In Progress.** The lab should only be marked Completed after the remaining evidence and documentation checks and the mutual completion review are finished.
