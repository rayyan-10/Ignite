
#  Guarded Agentic Healthcare Assistant

**Chronic Disease Care Planner (Diabetes & Hypertension)**

---

## 1. Project Overview

The **Guarded Agentic Healthcare Assistant** is a **modular, production-ready, agentic AI system** designed to provide **safe, educational healthcare guidance** for chronic disease management (Diabetes & Hypertension).

The system is built with:

* **LangGraph-based orchestration**
* **Multiple specialized agents**
* **Strict healthcare guardrails**
* **RAG over ADA/AHA guidelines**
* **Optional persistence (Supabase)**
* **Memory-aware conversations**

⚠️ **Disclaimer**
This system is **not a medical device** and does **not provide diagnosis or treatment**. It is intended strictly for **educational and planning support**.

---

## 2. High-Level System Flow

```
User Input
   │
   ▼
PII Redaction (Guardrails)
   │
   ▼
Intent + Emotion Extraction
   │
   ▼
Supervisor (LangGraph Router)
   │
   ├─ Health Guideline Agent (RAG + ADA/AHA)
   ├─ Log Agent (Supabase)
   ├─ Task Agent
   ├─ Calendar Agent
   └─ Motivation Agent
   │
   ▼
Clinical + Bias Validation
   │
   ▼
Response
   │
   ▼
Short-Term / Long-Term Memory Update
```

---

## 3. Complete Project Structure (Authoritative)

```
healthcare-agentic-assistant/
│
├── app/
│   ├── state/
│   │   ├── __init__.py
│   │   ├── schema.py              # AgentState (single source of truth)
│   │   └── config.py              # Centralized immutable config
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   └── client.py              # Groq LLM client wrapper
│   │
│   ├── extraction/
│   │   ├── __init__.py
│   │   └── intent_emotion.py      # Intent (rules) + emotion (LLM)
│   │
│   ├── guardrails/
│   │   ├── __init__.py
│   │   ├── pii.py                 # PII redaction (pre-LLM)
│   │   ├── clinical.py            # Clinical safety validator
│   │   ├── bias.py                # Bias mitigation
│   │   └── wrapper.py             # Guarded agent decorator
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── encryption.py          # Data-at-rest encryption
│   │   └── supabase.py            # Supabase abstraction layer
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── health_agent.py        # RAG-based health education
│   │   ├── task_agent.py          # Daily task generator
│   │   ├── motivation_agent.py    # Emotion-aware support
│   │   ├── log_agent.py           # Read-only health logs
│   │   ├── calendar_agent.py      # Calendar integration (mock/tool)
│   │   ├── tools.py               # Tool registry (LLM-callable)
│   │   └── supervisor.py          # Deterministic agent controller
│   │
│   ├── memory/
│   │   ├── __init__.py
│   │   ├── short_term.py          # Conversation-scoped memory
│   │   └── long_term.py           # Persistent user memory
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── embeddings.py          # Embedding model abstraction
│   │   └── retriever.py           # Vector search + retrieval
│   │
│   ├── graph/
│   │   ├── __init__.py
│   │   └── workflow.py            # LangGraph orchestration
│   │
│   ├── main.py                    # Application entry point
│   │
│   └── __init__.py
│
├── .env                           # Environment variables (local)
├── requirements.txt               # Python dependencies
├── README.md                      # Architecture & usage documentation
```

---

## 4. Folder Responsibilities (Why This Structure Works)

### `state/`

Defines **contracts only**.

* `schema.py` → shared agent state (TypedDict)
* `config.py` → immutable runtime configuration

No logic is allowed here.

---

### `llm/`

All **LLM access is centralized**.

* Prevents key leakage
* Allows easy model swaps
* Enforces consistent prompting

---

### `extraction/`

Responsible for **understanding the user**, not acting.

* Intent = deterministic (rules)
* Emotion = probabilistic (LLM)

---

### `guardrails/`

**Non-negotiable safety layer**.

* PII redaction before LLM
* Clinical validation after LLM
* Bias mitigation
* Guarded wrapper ensures no agent bypasses safety

---

### `db/`

Persistence boundary.

* Encryption applied here (never inside agents)
* Supabase access isolated for testability

---

### `agents/`

Each agent:

* Has **one responsibility**
* Is **side-effect aware**
* Can be tested independently

No agent controls routing — only the supervisor does.

---

### `memory/`

Explicit memory control.

* Short-term → conversation context
* Long-term → persistent user signals

No implicit LLM writes.

---

### `rag/`

Knowledge grounding.

* Embedding abstraction
* Retriever with source attribution
* Swappable backend (FAISS, Supabase Vector, Pinecone)

---

### `graph/`

Agent orchestration.

* Deterministic flow
* Replayable execution
* No hidden loops

---

## 5. Environment Setup

### 5.1 Install Dependencies

```bash
pip install -r requirements.txt
```

### 5.2 Configure Environment

Create `.env`:

```env
GROQ_API_KEY=your_groq_key
SUPABASE_URL=url
SUPABASE_KEY=key
ENCRYPTION_KEY=fernet_key
```

---

## 6. Running the Application

```bash
python app/main.py
```

Example queries:

* “What are ADA recommendations for blood sugar?”
* “Show my last reading”
* “Create a daily routine”
* “I feel anxious about my BP”

---

## 7. Safety Guarantees

✔ No diagnosis
✔ No prescriptions
✔ No medication changes
✔ PII removed before LLM calls
✔ Inclusive, neutral language
✔ Mandatory medical disclaimer

---

## 8. Why This Design Is Production-Grade

* Deterministic routing (Supervisor)
* LLMs never control system flow
* Guardrails at boundaries
* Replaceable components
* Healthcare-appropriate risk management

---

## 9. Intended Extensions

* Voice input (Whisper / Pipecat)
* Google Calendar API
* Supabase Vector embeddings
* Multilingual support
* FHIR / EHR integrations

---

