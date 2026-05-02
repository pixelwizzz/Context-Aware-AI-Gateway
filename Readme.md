# 🧠 Context-Aware AI Gateway

A backend middleware designed to make LLM integrations **more secure, controllable, and cost-efficient**.

---

## Overview

Most applications integrate LLMs by directly sending user input from the frontend to an AI provider. While this approach is simple, it introduces several issues:

* Unfiltered input can lead to **prompt injection risks**
* Users must manually craft prompts for better results
* No control over **usage patterns or cost**

This project introduces an **AI Gateway layer** that sits between the client and the LLM to address these concerns in a structured way.

---

## Architecture

```
Client → AI Gateway → LLM Provider
```

The gateway acts as a control layer that processes every request before it reaches the model.

---

## Key Features

### 1. Input Sanitization

Pre-processes user input to remove noise and reduce the risk of malformed or adversarial prompts.

### 2. Intent-Based Prompting

Maps user input to predefined contexts (e.g., `summary`, `coding`) and injects structured system prompts.
This removes the need for users to manually optimize prompts.

### 3. Decoupled Model Layer

The frontend is abstracted from the LLM provider.
Switching between models (e.g., OpenAI, Gemini) requires no frontend changes.

---

## Tech Stack

* FastAPI
* Python
* Docker (planned)

---

## Running Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Access the API docs at:
http://127.0.0.1:8000/docs

---

## Example Request

```json
POST /v1/chat

{
  "user_input": "Explain APIs",
  "intent_context": "summary"
}
```

---

## Roadmap

* [ ] Redis-based rate limiting for request control
* [ ] Semantic caching for faster responses and reduced LLM usage
* [ ] Integration with live LLM APIs (streaming support)
* [ ] Telemetry and logging (latency, token usage, request patterns)

---

## Notes

This project focuses on the **system design aspect of LLM integration**, particularly around control, scalability, and abstraction, rather than just API consumption.
