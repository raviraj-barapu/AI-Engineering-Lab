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
| Lab 01.3 | Structured LLM Outputs | Planned |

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

### Lab 01.2 — Controlled LLM Generation

**Objective:** Understand how prompting structures and generation parameters influence model responses, and evaluate the consistency and quality of generated outputs.

**What was implemented:**

- Compared basic, structured, and evidence-based prompts.
- Examined temperature settings.
- Executed repeated generation tests.
- Compared outputs using a qualitative evaluation rubric.
- Identified limitations of prompt-based evidence control.
- Documented observations and engineering implications.


### Lab 01.3 — Structured LLM Outputs

**Status:** In Progress

**Objective:** Build an LLM-powered structured classification workflow using Gemini, JSON schemas and Pydantic validation.

**What you'll learn:**
- Structured JSON generation using an LLM.
- Schema-constrained generation.
- Application-level validation using Pydantic.
- API error handling and response validation.
- Golden dataset creation and evaluation.
- Attribute-level and exact-match accuracy.
- Business-policy alignment and model error analysis.

**Implementation:**
- Gemini API
- Python
- Pydantic
- JSON
- Synthetic Support Ticket Intelligence dataset

**Key learning:** Structurally valid model output does not guarantee factual correctness or business-policy alignment.

**Documentation:** [Lab 01.3 — Structured LLM Outputs](docs/lab-01-3-structured-llm-outputs.md)


### Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| Development Environment | VS Code |
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| SDK | google-genai 3.12.0 |
| Configuration | python-dotenv |
| Version Control | Git |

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
├── src/
│   ├── gemini_first_inference.py
│   ├── prompt_comparison.py
│   └── generation_consistency.py
├── docs/
│   ├── architecture.md
│   ├── lab-01-1-first-llm-api-integration.md
│   ├── lab-01-2-controlled-llm-generation.md
│   └── llm-evaluation-rubric.md
├── .env.example
├── README.md
└── requirements.txt
```

## Documentation

| Resource | Description |
|---|---|
| [Architecture](docs/architecture.md) | High-level design of the LLM application |
| [Lab 01.1](docs/lab-01-1-first-llm-api-integration.md) | First LLM API integration and inference learning record |
| [Lab 01.2](docs/lab-01-2-controlled-llm-generation.md) | Controlled generation learning record |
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

## Advanced Learning and Extensions

Readers who want to explore beyond the completed engineering labs can investigate:

1. Calling the Gemini API directly using an HTTP client without the provider SDK.
2. Comparing SDK-based and direct HTTP implementations.
3. Implementing error handling and retry strategies.
4. Measuring end-to-end inference latency across repeated requests.
5. Comparing token consumption across different prompts.
6. Exploring structured output and response validation.
7. Comparing multiple models using a controlled evaluation dataset.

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

**Lab 01.1:** Completed — Mutual Knowledge Review Passed.

**Lab 01.2:** Completed — Mutual Knowledge Review Passed.

Completion refers to the learning and validation process. It does not imply that the implemented applications are production-ready.

## Future Direction

Subsequent engineering labs will progressively explore:

- Structured model responses.
- Output validation and schema enforcement.
- Model comparison and evaluation.
- More advanced LLM application patterns.
- Integration with retrieval-based systems.

Each lab will build on the concepts and engineering practices established in earlier work.

## License

This project is licensed under the MIT License. See [../../LICENSE](../../LICENSE) for details.