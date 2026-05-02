#  Context-Aware AI Gateway

> A backend gateway and testing interface for building **secure**, **controlled**, and **cost-efficient** LLM applications.

---

##  The Problem

Directly connecting a frontend to an LLM API works for demos — but breaks down in production:

| Challenge | Impact |
|---|---|
| No input control | Malformed or adversarial prompts reach the model |
| Prompt injection risk | Users can manipulate model behavior |
| No cost regulation | Unbounded token usage and API spend |

This project solves that with an **AI Gateway layer** — a structured control point between users and the model.

---

## 🏗 Architecture

```
┌─────────────────────────────────────┐
│           Streamlit UI              │
│         Testing Interface           │
│             Port 8501               │
└──────────────┬──────────────────────┘
               │  HTTP Request
               ▼
┌─────────────────────────────────────┐
│        AI Gateway — FastAPI         │
│             Port 8000               │
│                                     │
│  ┌─────────────┐  ┌──────────────┐  │
│  │    Input    │  │    Intent    │  │
│  │ Sanitization│─▶│   Routing    │  │
│  └─────────────┘  └──────┬───────┘  │
│                          │          │
│                 ┌────────▼────────┐  │
│                 │    Prompt       │  │
│                 │  Construction   │  │
│                 └─────────────────┘  │
└──────────────┬──────────────────────┘
               │  Structured Prompt
               ▼
┌─────────────────────────────────────┐
│           LLM Provider              │
│     Gemini · OpenAI · any model     │
└─────────────────────────────────────┘
```

Every request passes through the gateway before reaching the model — enforcing structure, consistency, and safety.

---

##  Key Features

###  Input Sanitization
Pre-processes user input to strip noise and reduce the likelihood of malformed or adversarial prompts reaching the model.

###  Intent-Based Prompting
Maps user input to predefined contexts (e.g. `summary`, `coding`) and automatically injects structured system prompts — no ad-hoc prompting.

###  Decoupled Frontend & Backend
The Streamlit UI talks to the FastAPI backend over HTTP — a clean separation of concerns that mirrors real-world system design.

### Unified Container Deployment
Both the API and UI run inside a single Docker container, keeping deployment simple and infrastructure overhead low.

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| Backend API | FastAPI |
| Frontend UI | Streamlit |
| Language | Python |
| Deployment | Docker |

---

## Getting Started

### Using Docker _(Recommended)_

```bash
docker build -t ai-gateway-full .
docker run -p 8000:8000 -p 8501:8501 ai-gateway-full
```

| Interface | URL |
|---|---|
| Frontend UI | http://localhost:8501 |
| API Docs (Swagger) | http://localhost:8000/docs |

---

### Local Development

**Backend**
```bash
uvicorn app.main:app --reload
```

**Frontend**
```bash
streamlit run app/streamlit_app.py
```

---

##  Example Request

```http
POST /v1/chat
Content-Type: application/json

{
  "user_input": "Explain APIs",
  "intent_context": "summary"
}
```

---


##  Design Philosophy

This project treats LLMs as **external systems that require controlled interaction** — not simple APIs you call freely.

The focus is on the system design layer:

- **Input control & validation** — what reaches the model matters
- **Prompt standardization** — consistent prompts yield consistent results
- **Service abstraction** — the frontend never knows which model is behind the gateway
- **Cost-aware architecture** — every token costs money; design accordingly

---

##  Summary

This repository demonstrates how to move from a basic LLM integration to a **structured, production-oriented architecture** with clear separation of concerns — built to scale, safe to deploy.

---

<div align="center">
  <sub>Built with FastAPI · Streamlit · Docker · Python</sub>
</div>