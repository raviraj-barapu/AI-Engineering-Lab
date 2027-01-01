
# AI Engineering Lab
## Experiment 01 — First LLM API Inference

A practical, experiment-driven journey into AI engineering, starting with the fundamentals of integrating Large Language Models into software applications.

This repository documents the implementation, technical concepts, architecture, observations and engineering decisions behind the first experiment in the AI Engineering Lab.

---

## About the AI Engineering Lab

The AI Engineering Lab is a hands-on learning initiative focused on developing practical engineering capabilities in modern AI application development.

The broader learning journey covers:

- Python and software engineering foundations
- Large Language Models and LLM application development
- Prompt engineering and structured AI responses
- Retrieval-Augmented Generation (RAG)
- AI agents and agentic systems
- Model evaluation and observability
- MLOps, LLMOps and AIOps
- Cloud engineering and application deployment

The learning philosophy is simple:

**Understand → Experiment → Build → Evaluate → Document → Publish**

The goal is to develop the ability to take an AI application from an initial idea through architecture, implementation, evaluation and deployment.

---

## Current Project

### Experiment 1.1 — First LLM API Inference

**Objective:** Build a basic Python application that communicates with a hosted Large Language Model through an API and SDK.

**What we implemented:**

- Configured a Python development environment.
- Created an isolated Python virtual environment.
- Integrated the Google GenAI Python SDK.
- Stored API credentials in a local environment file.
- Sent a prompt to a hosted Gemini model.
- Retrieved and inspected the generated response.
- Examined token usage and model metadata.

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

---

## Learning Paths

The repository's learning material is organized by difficulty and intended reader.

| Level | Intended audience | Learning expectation |
|---|---|---|
| Beginner | Readers new to the concept | Understand fundamentals and complete guided implementations |
| Intermediate | Readers with basic technical knowledge | Understand mechanisms and modify implementations |
| Advanced | Experienced developers | Explore architecture, optimization and engineering trade-offs |
| Expert / Deep Dive | Enthusiasts and experienced practitioners | Investigate complex design decisions, edge cases and advanced implementations |

The core experiment is the primary learning path. Advanced learning activities are optional.

---

## Repository Structure

```text
experiment-01-llm-api/
│
├── docs/
│   ├── architecture.md
│   ├── experiment-template.md
│   └── glossary.md
│
├── experiments/
│   └── experiment-01-learning-notes.md
│
├── src/
│   └── gemini_first_inference.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Documentation

| File | Description |
|---|---|
| `docs/architecture.md` | High-Level Design of the LLM application |
| `docs/experiment-template.md` | Standard documentation template for future experiments |
| `docs/glossary.md` | Technical terminology and definitions |
| `experiments/experiment-01-learning-notes.md` | Detailed learning notes and experiment observations |

---

## Getting Started

### Prerequisites

- Python 3.12 or compatible version
- Git
- Visual Studio Code or another Python development environment
- Google Gemini API key

### 1. Clone the repository

```bash
git clone <repository-url>
cd experiment-01-llm-api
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
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a local `.env` file using `.env.example` as a reference.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual `.env` file or API credentials.

### 5. Execute the experiment

```bash
python src/gemini_first_inference.py
```

The application should send a prompt to the selected Gemini model and display its response.

---

## Advanced Learning and Extensions

Readers who want to explore beyond the basic experiment can investigate:

1. Calling the Gemini API directly using an HTTP client without the provider SDK.
2. Comparing SDK-based and direct HTTP implementations.
3. Implementing error handling and retry strategies.
4. Measuring end-to-end inference latency across repeated requests.
5. Comparing token consumption across different prompts.
6. Exploring structured output and response validation.
7. Comparing multiple models using a controlled evaluation dataset.

These are extension activities, not completed capabilities of the current implementation.

---

## Engineering and Documentation Principles

This project follows a few important principles:

- Reproducible development environments.
- Clear separation of source code and documentation.
- Secure handling of credentials.
- Meaningful version-control practices.
- Explicit documentation of implementation decisions.
- Evidence-based observations and evaluation.
- Honest representation of limitations and maturity.
- Progressive learning without overwhelming beginners.

---

## Experiment Status

**Experiment 1.1: Completed — Mutual Knowledge Review Passed**

The first inference implementation was successfully executed, and the associated technical concepts were reviewed through a two-way knowledge assessment.

This status refers to the learning experiment. It does not imply that the application is production-ready or that the repository has been publicly published.

---

## Future Direction

This experiment establishes the foundation for subsequent work in:

- Prompt engineering
- Structured model responses
- Model comparison and evaluation
- AI application development
- Retrieval-Augmented Generation
- AI agents and agentic workflows
- Cloud deployment and AI operations

Each experiment will build on the concepts and engineering practices established in earlier work.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.