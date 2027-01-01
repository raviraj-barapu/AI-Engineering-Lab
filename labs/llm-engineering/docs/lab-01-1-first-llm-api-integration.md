
# Experiment 1.1 — First LLM API Inference

## 1. Experiment Objective

Understand how a Python application communicates with a hosted Large Language Model (LLM) through a provider's API and SDK.

The objective was not to build or train an LLM. It was to build a working application that sends an input prompt to an existing hosted model, receives its response, and inspects the response metadata.

## 2. Development Environment

| Component | Configuration |
|---|---|
| Operating System | macOS |
| Programming Language | Python 3.12.16 |
| Code Editor | Visual Studio Code |
| Version Control | Git |
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| Python SDK | google-genai 3.12.0 |
| Configuration Management | python-dotenv |
| API Authentication | Gemini API key stored locally in `.env` |

A Python virtual environment (`.venv`) was used to isolate project dependencies.

## 3. What We Built

A basic Python application that:

1. Loads configuration from the local environment.
2. Retrieves the Gemini API key.
3. Validates that the key is present.
4. Initializes the Google GenAI SDK client.
5. Sends a prompt to the selected Gemini model.
6. Receives the generated response.
7. Prints the response.
8. Inspects response metadata, including token usage and model version.

### Implementation

The initial implementation is available in:

`src/gemini_first_inference.py`

The application uses the Google GenAI Python SDK to communicate with Gemini.

## 4. High-Level Architecture

The application follows this communication flow:

User Prompt  
→ Python Application  
→ Google GenAI SDK  
→ HTTPS Request  
→ Gemini API Service  
→ Selected Gemini Model  
→ Generated Response  
→ Python Application  
→ User

The model inference takes place on Google's infrastructure, not on the local development machine.

## 5. Key Technical Concepts Learned

### 5.1 Python Runtime and Dependencies

- Python 3.12.16 is the runtime used to execute the application.
- Libraries such as `google-genai` and `python-dotenv` are external dependencies.
- A virtual environment isolates project dependencies.
- Dependency resolution helps determine compatible versions of packages.

### 5.2 Git and GitHub

- Git provides local version control.
- GitHub hosts remote Git repositories.
- The project was initialized as a local Git repository and an initial commit was created.

### 5.3 Environment Variables and Configuration

- `.env` stores local configuration values and secrets.
- `.env.example` provides a template without exposing actual credentials.
- `.gitignore` prevents sensitive and unnecessary files from being committed.
- `python-dotenv` loads values from `.env` into the process environment.
- Python's built-in `os` module provides access to environment variables through functions such as `os.getenv()`.

### 5.4 API and SDK

- An API defines an interface through which software systems communicate.
- An SDK provides developer tools and abstractions to interact with an API.
- The Google GenAI SDK simplifies communication with the Gemini API.
- The SDK is not the model itself.
- An application can also communicate with an API directly using an HTTP client, without the provider's SDK, provided it implements the required request and response handling.

### 5.5 Client Initialization and Inference

The application initializes the client using:

`genai.Client(api_key=api_key)`

This creates an SDK client configured to communicate with the Gemini API using the supplied credentials.

The inference request uses:

`client.models.generate_content(...)`

The model parameter identifies the model, while the contents parameter carries the input prompt.

### 5.6 Response Object

The API returns a structured response object:

`google.genai.types.GenerateContentResponse`

The application can access different parts of the response, including:

- `response.text` — generated text.
- `response.usage_metadata` — token usage information.
- `response.model_version` — model version reported in the response.

The response object contains more information than just the generated text.

## 6. Actual Experiment Observations

The following values were observed during the successful inference request:

| Metric | Observed Value |
|---|---:|
| Model | gemini-3.5-flash-lite |
| Prompt tokens | 16 |
| Candidate/output tokens | 802 |
| Total tokens | 818 |
| Service tier | STANDARD |
| Response type | GenerateContentResponse |

These are observations from one successful request, not benchmark results.

### Important distinction

Successful inference confirms that the application can communicate with the model and receive a response. It does not establish that the response is factually correct, reliable, secure, or suitable for production.

## 7. Challenges Encountered

### 7.1 Azure Inference Quota

The initial attempt to use Azure-hosted model inference encountered an insufficient-quota error.

The issue was related to inference quota availability, rather than a Python implementation error.

The experiment was temporarily moved to Google Gemini so that the core LLM API concepts could be explored without waiting for Azure quota availability.

### 7.2 Model Availability

The initially selected Gemini model returned a model availability error.

The model was changed to `gemini-3.5-flash-lite`, after which inference succeeded.

This highlighted the importance of checking model availability and lifecycle information when integrating hosted models.

## 8. Architecture and Engineering Understanding

### High-Level Design (HLD)

The HLD identifies the major components and their interactions:

- User/application input
- Python application
- Google GenAI SDK
- Gemini API service
- Hosted model
- Response returned to the application

### Low-Level Design (LLD)

At the implementation level, the application performs these logical operations:

1. Load environment configuration.
2. Retrieve API credentials.
3. Validate credential presence.
4. Initialize the SDK client.
5. Construct and send an inference request.
6. Receive and inspect the response.
7. Display the generated output.

These are logical responsibilities within the current application, not necessarily separate software modules.

## 9. Current Limitations and Areas Not Yet Tested

The experiment establishes basic API connectivity and response handling. The following areas remain outside its completed scope:

- Systematic output-quality evaluation.
- Factual accuracy and hallucination testing.
- Repeated latency measurement and statistical analysis.
- Cost analysis using applicable provider pricing.
- Retry and error-handling strategies.
- Rate-limit handling.
- Structured output validation.
- Security and production-readiness assessment.
- Streaming inference.
- Multi-model comparison.

No measured latency or cost benchmark was established in this experiment.

## 10. Key Engineering Takeaways

1. An application can use an existing hosted LLM without building or training the model.
2. The SDK simplifies API communication but does not replace the underlying API.
3. Inference happens on the provider's infrastructure.
4. API connectivity and successful output generation are only the first steps in LLM engineering.
5. Model selection must consider the use case, quality, latency, cost, reliability, and capabilities.
6. Model availability and deprecation must be considered in application design.
7. Observability helps establish what happened during execution; evaluation determines whether the output meets requirements.
8. A working prototype is not automatically a production-ready AI application.

## 11. Experiment Completion Status

**Status: Completed — Mutual Review Passed**

The implementation was successfully executed, the technical concepts were discussed, and the user's understanding was assessed through a two-way review.

**Next step:** Create the architecture reference and technical decision records before proceeding to the next experiment.
