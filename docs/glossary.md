
# AI Engineering Glossary

A growing reference of technical terminology encountered throughout the AI Engineering Lab.

The glossary is organized to help readers understand concepts progressively, from foundational software engineering to advanced AI engineering.

## How to use this glossary

- **Beginner:** Understand the basic meaning and purpose.
- **Intermediate:** Understand how the concept works and how it is used.
- **Advanced:** Explore implementation details, trade-offs and deeper engineering implications.

Each definition links concepts to practical experiments wherever possible.

---

## 1. Software Engineering Foundations

### Python Runtime

**Level:** Beginner

The Python runtime is the environment that executes Python code. It interprets and runs the instructions written in Python.

**Example:** Python 3.12.16 is the runtime used in our first experiment.

### Dependency

**Level:** Beginner

A dependency is an external library or package that an application needs to function.

**Example:** `google-genai` is a dependency used to communicate with the Gemini API.

### Virtual Environment

**Level:** Beginner

A virtual environment is an isolated Python environment that allows a project to maintain its own dependencies without interfering with other Python projects.

**Example:** Our project uses `.venv`.

### Dependency Resolution

**Level:** Intermediate

Dependency resolution is the process of determining compatible versions of packages and their dependencies so that they can work together.

### Version Control

**Level:** Beginner

Version control is a system for tracking changes to files over time, allowing developers to review history and manage different versions of their work.

**Example:** Git.

### Git Repository

**Level:** Beginner

A Git repository is a project directory tracked by Git. It contains the project's files and its version history.

### GitHub

**Level:** Beginner

GitHub is a platform for hosting Git repositories and collaborating on software projects.

---

## 2. APIs and LLM Foundations

### API — Application Programming Interface

**Level:** Beginner

An API defines a set of rules and interfaces that allow one software system to communicate with another.

**Example:** Our Python application communicates with Google's Gemini API to request model inference.

### SDK — Software Development Kit

**Level:** Beginner

An SDK is a collection of tools, libraries and abstractions that helps developers integrate with a platform or service.

**Example:** `google-genai` is Google's Python SDK for interacting with Gemini.

### HTTP — Hypertext Transfer Protocol

**Level:** Beginner

HTTP is an application-layer protocol used for communication between systems over a network.

### HTTPS

**Level:** Beginner

HTTPS is HTTP communication protected using TLS encryption.

**Example:** Our application uses HTTPS to communicate with the Gemini API.

### LLM — Large Language Model

**Level:** Beginner

A Large Language Model is a machine learning model trained on large amounts of data to understand and generate language.

**Example:** Google's Gemini models.

### Inference

**Level:** Beginner

Inference is the process of using an already-trained model to generate predictions or outputs from an input.

**Example:** Sending a prompt to Gemini and receiving a generated response.

### Model

**Level:** Beginner

A model is a computational system that has learned patterns from data and can perform tasks such as prediction, classification or generation.

### Prompt

**Level:** Beginner

A prompt is the input or instruction provided to a model to guide its response.

### Token

**Level:** Beginner

A token is a unit of text processed by a language model. Depending on the tokenizer, a token may represent a word, part of a word, punctuation or another text unit.

### Context

**Level:** Intermediate

Context is the information available to a model when generating a response. It may include the current prompt, conversation history and other supplied information.

---

## 3. Application Architecture

### Client

**Level:** Beginner

A client is an application or component that initiates communication with another service.

**Example:** Our Python application acts as a client when it sends a request to the Gemini API.

### API Service

**Level:** Intermediate

An API service exposes an interface through which applications can access functionality provided by a backend system.

### HLD — High-Level Design

**Level:** Intermediate

High-Level Design describes the major components of a system, their responsibilities and how they interact.

### LLD — Low-Level Design

**Level:** Intermediate

Low-Level Design describes implementation details such as functions, classes, data structures, validation and error handling.

### Architecture

**Level:** Beginner

Architecture describes the structure of a software system, its components, their relationships and the principles guiding its design.

---

## 4. Configuration and Security

### Environment Variable

**Level:** Beginner

An environment variable is a key-value pair made available to a running process through its environment.

**Example:** `GEMINI_API_KEY`.

### API Key

**Level:** Beginner

An API key is a credential used by an application to authenticate or identify itself when accessing an API.

**Security note:** API keys must not be committed to public repositories.

### Authentication

**Level:** Beginner

Authentication is the process of verifying the identity or credentials of a user or application.

### Configuration Management

**Level:** Intermediate

Configuration management is the practice of managing application settings separately from application logic.

### Secret Management

**Level:** Intermediate

Secret management involves securely storing, accessing, rotating and protecting sensitive credentials such as API keys and passwords.

---

## 5. LLM Engineering and Evaluation

### Latency

**Level:** Beginner

Latency is the time taken for a request to produce a response.

**Example:** Measuring the time between sending a Gemini request and receiving its complete response.

### Observability

**Level:** Intermediate

Observability is the ability to understand a system's internal behavior using information such as logs, metrics and traces.

### Evaluation

**Level:** Intermediate

Evaluation is the process of assessing whether a model or application meets defined quality and performance requirements.

### Hallucination

**Level:** Intermediate

A hallucination is a model-generated statement that is incorrect, unsupported or fabricated but presented as though it were factual.

### Model Deprecation

**Level:** Intermediate

Model deprecation is the process through which a provider announces that a model or model version is being phased out or will no longer be supported.

### Reliability

**Level:** Intermediate

Reliability is the ability of a system to perform its intended function consistently under defined conditions.

---

## 6. Experiment 1.1 — Concepts Applied

The following concepts were encountered and applied during our first LLM API experiment:

| Concept | How it was used |
|---|---|
| Python Runtime | Executed the application |
| Virtual Environment | Isolated project dependencies |
| Dependency | Installed the Google GenAI SDK |
| Environment Variable | Stored API credentials locally |
| API | Enabled communication with Gemini |
| SDK | Simplified API interaction |
| Client | Initialized communication with Gemini |
| Prompt | Supplied the model input |
| Inference | Generated a response |
| Token | Measured input and output usage |
| Response Object | Provided generated text and metadata |
| HLD / LLD | Described system architecture and implementation |

---
## 7. Engineering Lab 01.2 — Controlled LLM Generation

### Temperature

**Level:** Intermediate

Temperature is a generation parameter that influences the variation in token selection when a language model generates a response.

Higher temperature settings generally allow more variation, while lower settings generally produce less variation.

**Example:** We compared temperature settings of 0.2 and 0.8 using the same model and prompt.

### Sampling

**Level:** Intermediate

Sampling is the process through which a language model selects the next token from its probability distribution during generation.

Generation parameters such as temperature influence this selection process.

### Prompt Engineering

**Level:** Beginner

Prompt engineering is the practice of designing and refining instructions, context and constraints to guide a language model towards a desired response.

**Example:** We compared basic, structured and evidence-based prompts in Engineering Lab 01.2.

### Evidence Grounding

**Level:** Intermediate

Evidence grounding is the practice of ensuring that generated statements are supported by supplied information or identifiable evidence.

It involves distinguishing established facts from assumptions, hypotheses and unsupported claims.

### Repeatability

**Level:** Intermediate

Repeatability describes the degree to which an experiment produces similar results when repeated under comparable conditions.

**Example:** We executed the same prompt three times at each temperature setting to observe output variation.

### Evaluation Rubric

**Level:** Intermediate

An evaluation rubric is a defined set of criteria and scoring guidance used to assess the quality of an output consistently.

**Example:** The AI Engineering Lab uses Fact Preservation, Hypothesis Discipline, Recommendation Consistency and Output Completeness as its initial core evaluation dimensions.

### Structured Prompting

**Level:** Beginner

Structured prompting organises instructions, context, constraints and expected output sections to guide a language model towards a more organised response.

## 8. Engineering Lab 01.3 - Structured LLM Outputs

### Schema-Constrained Generation
A method of guiding an LLM to generate output that follows a predefined structure or schema, such as a JSON schema. Structural compliance does not guarantee factual correctness.

### Pydantic
A Python library used to validate data against declared models, types and constraints. In this lab, it validates the LLM-generated support ticket independently of the model's generation constraints.

### Golden Dataset
A curated dataset containing representative inputs and reference labels, used to evaluate a model's outputs against an agreed baseline.

### Reference Labels
Expected values assigned to dataset examples and used as the comparison baseline during model evaluation.

### Attribute-Level Accuracy
The proportion of correct predictions for an individual field or attribute, calculated across successfully evaluated records.

### Exact-Match Accuracy
The proportion of records for which every evaluated attribute matches its corresponding reference label.

### Execution Coverage
The proportion of dataset records successfully processed and evaluated. API failures should be reported separately from classification errors.

### Benchmark Validity
The degree to which a benchmark dataset and its reference labels accurately represent the intended task, business policies and evaluation objectives.

## 9. Glossary Maintenance Rules

1. Add new technical terms when they are introduced in an experiment.
2. Prefer clear definitions before introducing complex terminology.
3. Include practical examples wherever possible.
4. Link terms to the experiment in which they were first applied.
5. Update definitions when our understanding becomes more precise.
6. Avoid duplicate entries and inconsistent terminology.
7. Keep beginner explanations accessible while preserving links to deeper technical material.

**Last updated:** January 2027
