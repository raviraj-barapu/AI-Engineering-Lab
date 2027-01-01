
# Architecture Document — Experiment 1.1
## First LLM API Inference Using Google Gemini

| Attribute | Details |
|---|---|
| Project | AI Engineering Lab |
| Experiment | 1.1 — First LLM API Inference |
| Architecture Level | High-Level Design (HLD) |
| Application Type | Python-based LLM application |
| LLM Provider | Google Gemini |
| Model | gemini-3.5-flash-lite |
| Status | Implemented and successfully tested |
| Version | 1.0 |

---

## 1. Purpose

This document describes the high-level architecture of the first LLM application developed as part of the AI Engineering Lab.

The application demonstrates how a locally executed Python program can communicate with a hosted Large Language Model through an API and a provider-supported SDK.

The objective is to understand the major components, their responsibilities, the communication flow and the boundaries between the local application and the hosted model infrastructure.

This experiment does not involve training or hosting an LLM locally.

---

## 2. Architecture Overview

The application follows a simple client-to-service architecture.

The Python application runs locally on the developer's machine. It uses the Google GenAI SDK to communicate with the Gemini API over HTTPS.

The Gemini API service handles the request and makes the selected model available for inference.

The generated response is returned to the Python application, which extracts and displays the output.

### 2.1 High-Level Architecture Diagram

```mermaid
flowchart TD
    U["User"]
    APP["Python Application<br/>Local Machine"]
    CFG["Configuration Loader<br/>python-dotenv"]
    ENV["Environment Variables<br/>GEMINI_API_KEY"]
    SDK["Google GenAI Python SDK"]
    API["Gemini API Service"]
    MODEL["Gemini Model<br/>gemini-3.5-flash-lite"]
    RESP["Structured API Response"]
    OUT["Response Handler<br/>Text and Metadata"]

    U -->|"Provides prompt"| APP
    APP --> CFG
    CFG --> ENV
    ENV -->|"Credential supplied"| SDK
    APP -->|"Inference request"| SDK
    SDK -->|"HTTPS request"| API
    API --> MODEL
    MODEL -->|"Generated output"| API
    API -->|"API response"| SDK
    SDK --> RESP
    RESP --> OUT
    OUT -->|"Displays response"| U
```

**Note:** The diagram represents the logical architecture. Configuration loading and credential retrieval happen locally; the provider performs authentication and request processing on its infrastructure. The diagram does not imply that authentication is a separate application service.

---

## 3. Component Description

### 3.1 User

The user provides the input prompt to the Python application.

In this experiment, the prompt is defined directly in the application source code.

### 3.2 Python Application

The Python application is the main execution component.

Responsibilities:

- Load configuration.
- Retrieve the API credential.
- Validate that the credential is present.
- Initialize the SDK client.
- Submit an inference request.
- Process the response.
- Display generated output and metadata.

Source file:

`src/gemini_first_inference.py`

### 3.3 Configuration Loader

The application uses `python-dotenv` to load environment variables from the local `.env` file.

The API key is retrieved using Python's `os.getenv()` function.

The application performs a local presence check before initializing the client.

### 3.4 Google GenAI SDK

The SDK provides a convenient interface for communicating with the Gemini API.

The application initializes a client using:

```python
client = genai.Client(api_key=api_key)
```

It submits an inference request using:

```python
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Your prompt goes here"
)
```

The SDK handles the underlying API communication and provides a structured response to the application.

### 3.5 Gemini API Service

The Gemini API is the provider-managed interface through which the application accesses model functionality.

Its responsibilities include processing API requests, handling authentication and applicable request validation, and providing access to the requested model.

### 3.6 Hosted Gemini Model

The selected model is:

`gemini-3.5-flash-lite`

The model processes the supplied prompt and generates the response.

Inference takes place on Google's infrastructure rather than on the local machine.

### 3.7 Response Handler

The application receives a structured response object.

The following fields were inspected:

- `response.text`
- `response.usage_metadata`
- `response.model_version`

The application extracts the generated text and displays the available metadata.

---

## 4. Request and Response Flow

The execution sequence is as follows:

1. The Python application starts.
2. The configuration loader reads the local environment configuration.
3. The application retrieves the Gemini API key.
4. The application checks whether the key is present.
5. The Google GenAI client is initialized.
6. The application constructs an inference request containing the model identifier and prompt.
7. The SDK sends the request to the Gemini API over HTTPS.
8. The Gemini API service processes the request and accesses the selected model.
9. The model generates a response.
10. The API returns the response through the SDK.
11. The Python application extracts the generated text and response metadata.
12. The output is displayed to the user.

---

## 5. Security Considerations

The experiment uses an API key to access the Gemini API.

The following practices are adopted:

- API credentials are stored locally in `.env`.
- `.env` is excluded from Git tracking using `.gitignore`.
- `.env.example` provides a configuration template without actual credentials.
- The API key is not hardcoded into the application source code.
- The application checks for missing credentials before making an API request.

The current implementation performs only a local presence check. Actual credential verification is handled by the provider during API communication.

This is a foundational security approach, not a complete production-grade secret-management solution.

---

## 6. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Programming Language | Python 3.12.16 | Application execution |
| SDK | google-genai 3.12.0 | Gemini API integration |
| Configuration | python-dotenv | Load local environment configuration |
| Environment Access | os | Retrieve environment variables |
| LLM Provider | Google Gemini | Hosted model service |
| Transport | HTTPS | Network communication |
| Version Control | Git | Source code history |
| Development Environment | VS Code | Application development |

---

## 7. Architectural Boundaries

### Local Development Environment

The following components execute locally:

- Python application
- Configuration loading
- Environment variable retrieval
- SDK client initialization
- Response handling and output display

### Provider Infrastructure

The following capabilities are provided by Google:

- Gemini API service
- API-side authentication and request processing
- Hosted model inference
- Generation of the model response

The local application does not manage the underlying model infrastructure.

---

## 8. Current Architecture Limitations

The current implementation is intentionally minimal.

It does not yet include:

- Dedicated application configuration module.
- Separate service or API integration layer.
- Retry and timeout strategies explicitly configured by the application.
- Structured application logging.
- Centralized monitoring or tracing.
- Automated testing.
- Request validation beyond credential presence.
- User-facing application interface.
- Streaming responses.
- Production-grade secret management.

These are potential engineering improvements and should not be interpreted as implemented capabilities.

---

## 9. Future Architectural Evolution

As the AI Engineering Lab progresses, this architecture can evolve to include:

- Modular application design.
- Dedicated model integration layer.
- Multiple model providers.
- Prompt management.
- Structured output validation.
- Evaluation frameworks.
- Observability and monitoring.
- Caching and retry mechanisms.
- API interfaces using FastAPI.
- Containerization using Docker.
- Cloud deployment and managed identity.

These capabilities will be introduced through subsequent experiments rather than added prematurely to this implementation.

---

## 10. Conclusion

Experiment 1.1 successfully demonstrates the basic architecture of a Python application communicating with a hosted LLM through an SDK and API.

It establishes the foundational understanding required for subsequent work involving prompt engineering, structured outputs, retrieval-augmented generation, AI agents and production-oriented AI application engineering.

The architecture is intentionally simple, reproducible and suitable as a starting point for progressive engineering improvements.

---

**Document owner:** AI Engineering Lab  
**Last updated:** January 2027
