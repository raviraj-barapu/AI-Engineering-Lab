# LLM Engineering

A practical learning and implementation track focused on understanding how Large Language Models are integrated, controlled, evaluated, and applied in software systems.

## About This Domain

LLM Engineering is the first engineering domain within the AI Engineering Lab.

It focuses on developing the technical capabilities required to build applications using hosted and locally accessible Large Language Models.

The learning journey progresses from basic model integration to controlled generation, structured responses, evaluation, and eventually more advanced LLM application patterns.

The learning philosophy is:

**Understand → Implement → Evaluate → Validate → Document → Publish**

## Engineering Lab Roadmap

| Engineering Lab | Focus | Status |
|---|---|---|
| Lab 01.1 | First LLM API Integration and Inference | Completed |
| Lab 01.2 | Controlled LLM Generation | Completed |
| Lab 01.3 | Structured LLM Outputs | Completed |

Completion requires implementation, documentation and mutual knowledge validation.

## Completed Engineering Labs

### Lab 01.1 — First LLM API Integration and Inference

**Objective:** Build a basic Python application that communicates with a hosted Large Language Model through an API and SDK.

**What was implemented:**

- Configured a Python development environment.
- Created an isolated Python virtual environment.
- Integrated the Google GenAI Python SDK.
- Stored API credentials in a local environment file.
- Sent a prompt to a hosted Gemini model.
- Retrieved and inspected the generated response.
- Examined token usage and model metadata.

**Key learning:** Understanding the basic interaction between a Python application, an LLM provider, an API and an SDK.

### Lab 01.2 — Controlled LLM Generation

**Objective:** Understand how prompting structures and generation parameters influence model responses, and evaluate the consistency and quality of generated outputs.

**What was implemented:**

- Compared basic, structured, and evidence-based prompts.
- Examined temperature settings.
- Executed repeated generation tests.
- Compared outputs using a qualitative evaluation rubric.
- Identified limitations of prompt-based evidence control.
- Documented observations and engineering implications.

**Key learning:** Prompt engineering and generation parameters influence model behaviour, but do not independently guarantee factual correctness or reliability.

### Lab 01.3 — Structured LLM Outputs

**Objective:** Build an LLM-powered structured classification workflow using Gemini, JSON schemas and Pydantic validation.

**What was implemented:**

- Implemented schema-constrained JSON generation using Gemini.
- Created separate generation and application-validation schemas.
- Implemented independent Pydantic validation.
- Tested invalid values, missing fields and unexpected fields.
- Implemented API error handling and bounded retry logic.
- Created a synthetic Support Ticket Intelligence golden dataset.
- Built an evaluation runner to compare model outputs against reference labels.
- Measured category, priority, sentiment and human-review accuracy.
- Calculated exact-match accuracy and execution coverage.
- Compared two evaluation runs and documented observed differences.
- Implemented automated schema tests (4 tests passed).

**Key learning:** Structurally valid model output does not guarantee factual correctness, benchmark validity or business-policy alignment.

**Experimental limitation:** The second evaluation run contains a dataset-version metadata discrepancy. The observed performance differences are documented without claiming that a single prompt change conclusively caused them.

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Development Environment | VS Code |
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| SDK | google-genai 3.12.0 |
| Configuration | python-dotenv |
| Data Validation | Pydantic |
| Data Format | JSON |
| Automated Testing | Python unittest |
| Version Control | Git and GitHub |

## Learning Paths

Learning material is organized by difficulty and intended reader.

| Level | Intended audience | Learning expectation |
|---|---|---|
| Beginner | Readers new to the concept | Understand fundamentals and complete guided implementations |
| Intermediate | Readers with basic technical knowledge | Understand mechanisms and modify implementations |
| Advanced | Experienced developers | Explore architecture, optimization and engineering trade-offs |
| Expert / Deep Dive | Enthusiasts and experienced practitioners | Investigate complex design decisions, edge cases and advanced implementations |

The core engineering lab is the primary learning path. Advanced learning activities are optional.

## Domain Structure

```text
llm-engineering/
├── data/
│   ├── golden_support_tickets_v1.json
│   └── golden_support_tickets_v1.1.json
├── docs/
│   ├── architecture.md
│   ├── lab-01-1-first-llm-api-integration.md
│   ├── lab-01-2-controlled-llm-generation.md
│   ├── lab-01-3-structured-llm-outputs.md
│   └── llm-evaluation-rubric.md
├── results/
│   ├── run_20270102_101526.json
│   └── run_20270102_104457.json
├── src/
│   ├── gemini_first_inference.py
│   ├── prompt_comparison.py
│   ├── generation_consistency.py
│   ├── ticket_schema.py
│   ├── structured_ticket_generation.py
│   ├── evaluate_golden_dataset.py
│   └── test_ticket_schema.py
├── .env.example
├── README.md
└── requirements.txt
```

The actual `.env` file is maintained locally and excluded from version control.

## Documentation

| Resource | Description |
|---|---|
| [Architecture](docs/architecture.md) | High-level design of the LLM application |
| [Lab 01.1](docs/lab-01-1-first-llm-api-integration.md) | First LLM API integration and inference learning record |
| [Lab 01.2](docs/lab-01-2-controlled-llm-generation.md) | Controlled generation learning record |
| [Lab 01.3](docs/lab-01-3-structured-llm-outputs.md) | Structured generation, validation and evaluation |
| [Evaluation Rubric](docs/llm-evaluation-rubric.md) | Qualitative framework for evaluating LLM outputs |
| [Technical Glossary](../../docs/glossary.md) | Technical terminology and definitions |
| [Engineering Lab Template](../../docs/engineering-lab-template.md) | Reusable documentation template |

## Getting Started

### Prerequisites

- Python 3.12 or compatible version
- Git
- Visual Studio Code or another Python development environment
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/raviraj-barapu/AI-Engineering-Lab.git
cd AI-Engineering-Lab
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r labs/llm-engineering/requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file inside `labs/llm-engineering/` using `.env.example` as a reference.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual `.env` file or API credentials.

### 5. Execute the first inference implementation

```bash
python labs/llm-engineering/src/gemini_first_inference.py
```

The application sends a prompt to the selected Gemini model and displays its response.

### 6. Execute controlled generation exercises

Prompt comparison:

```bash
python labs/llm-engineering/src/prompt_comparison.py
```

Generation consistency:

```bash
python labs/llm-engineering/src/generation_consistency.py
```

### 7. Execute structured output validation tests

```bash
python -m unittest discover \
  -s labs/llm-engineering/src \
  -p "test_*.py" -v
```

### 8. Execute the golden dataset evaluation

```bash
python labs/llm-engineering/src/evaluate_golden_dataset.py
```

The evaluation runner uses the configured Gemini model to process the golden dataset and records evaluation results under the `results/` directory.

API access and quota availability are required for live model execution.

## Advanced Learning and Extensions

Readers who want to explore beyond the completed engineering labs can investigate:

1. Calling the Gemini API directly using an HTTP client without the provider SDK.
2. Comparing SDK-based and direct HTTP implementations.
3. Measuring end-to-end inference latency across repeated requests.
4. Comparing token consumption across different prompts.
5. Comparing multiple models using controlled evaluation datasets.
6. Exploring more advanced structured data contracts and validation strategies.
7. Investigating evaluation reproducibility, statistical confidence and dataset quality.
8. Exploring model observability, tracing and operational monitoring.

These are extension activities, not completed capabilities of the current implementation.

## Engineering and Documentation Principles

This domain follows these principles:

- Reproducible development environments.
- Clear separation of source code and documentation.
- Secure handling of credentials.
- Meaningful version-control practices.
- Explicit documentation of implementation decisions.
- Evidence-based observations and evaluation.
- Honest representation of limitations and maturity.
- Progressive learning without overwhelming beginners.

## Domain Progress

**Lab 01.1:** Completed — Mutual Knowledge Validation Passed.

**Lab 01.2:** Completed — Mutual Knowledge Validation Passed.

**Lab 01.3:** Completed — Mutual Knowledge Validation Passed.

Completion refers to the learning and validation process. It does not imply that the implemented applications are production-ready.

## Future Direction

Subsequent engineering labs will progressively explore:

- Advanced LLM application patterns.
- Model comparison and evaluation extensions.
- Integration with retrieval-based systems.
- More advanced reliability and observability practices.

Each lab will build on the concepts and engineering practices established in earlier work.

## License

This project is licensed under the MIT License. See [../../LICENSE](../../LICENSE) for details.
