# 🏛️ System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                          │
├─────────────────────────┬───────────────────────────────────────┤
│   CLI (main.py)         │   Web UI (app.py - Streamlit)        │
│   - Submit tickets      │   - Submit tickets                    │
│   - List history        │   - View history                      │
│   - View stats          │   - Interactive analytics             │
└───────────┬─────────────┴──────────────┬────────────────────────┘
            │                            │
            └────────────┬───────────────┘
                         │
                         ▼
            ┌────────────────────────┐
            │   ORCHESTRATION        │
            │   (main.py logic)      │
            │   - Input validation   │
            │   - Error handling     │
            │   - Logging            │
            └────────┬───────────────┘
                     │
         ┌───────────┼───────────┐
         │                       │
         ▼                       ▼
┌────────────────┐      ┌────────────────┐
│   AI ENGINE    │      │   DATABASE     │
│   (model.py)   │      │   (database.py)│
├────────────────┤      ├────────────────┤
│ Classification │      │ SQLite Storage │
│   - BART-MNLI  │      │ - Create       │
│   - Zero-shot  │      │ - Read         │
│                │      │ - Update       │
│ Generation     │      │ - Statistics   │
│   - DistilGPT2 │      │ - Export       │
│   - Templates  │      └────────────────┘
└────────────────┘
         │
         ▼
┌────────────────┐
│   UTILITIES    │
│   (utils.py)   │
├────────────────┤
│ - Logging      │
│ - Formatting   │
│ - Validation   │
│ - Helpers      │
└────────────────┘
```

## Data Flow Diagram

```
┌──────────────┐
│ User Input   │
│ "WiFi issue" │
└──────┬───────┘
       │
       ▼
┌──────────────────┐
│ Input Validation │
│ - Length check   │
│ - Sanitization   │
└──────┬───────────┘
       │
       ▼
┌──────────────────────────────┐
│ AI Classification            │
│ Input: "WiFi issue"          │
│ Model: BART-MNLI             │
│ Candidates: [networking,     │
│   login_issues, performance, │
│   billing, other]            │
│ Output: {                    │
│   category: "networking",    │
│   confidence: 0.923          │
│ }                            │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│ Solution Generation          │
│ Input: Ticket text + Category│
│ Model: DistilGPT2            │
│ Prompt Engineering:          │
│   "IT Support Ticket         │
│    Category: Networking      │
│    Issue: WiFi issue         │
│    Solution:"                │
│ Output: Step-by-step guide   │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────────────────┐
│ Database Storage             │
│ INSERT INTO tickets VALUES:  │
│   - ticket_text              │
│   - category                 │
│   - recommended_solution     │
│   - timestamp                │
│   - confidence_score         │
│ Returns: ticket_id           │
└──────┬───────────────────────┘
       │
       ▼
┌──────────────────┐
│ User Response    │
│ Display:         │
│   - Ticket ID    │
│   - Category     │
│   - Confidence   │
│   - Solution     │
└──────────────────┘
```

## Component Interaction

```
┌─────────────────────────────────────────────────────────────┐
│                    STREAMLIT WEB APP                         │
└───┬────────────┬────────────┬───────────────────────────┬───┘
    │            │            │                           │
    │ Submit     │ History    │ Analytics                 │ State
    │ Ticket     │ View       │ Dashboard                 │ Mgmt
    │            │            │                           │
    ▼            ▼            ▼                           ▼
┌────────┐  ┌────────┐  ┌──────────┐              ┌──────────┐
│ Form   │  │ Expander│ │ Plotly   │              │ Session  │
│ Input  │  │ List   │  │ Charts   │              │ Cache    │
└───┬────┘  └───┬────┘  └────┬─────┘              └──────────┘
    │           │             │
    └───────────┼─────────────┘
                │
                ▼
        ┌───────────────┐
        │  Process      │
        │  Ticket       │
        └───────┬───────┘
                │
    ┌───────────┼────────────┐
    │                        │
    ▼                        ▼
┌─────────┐            ┌──────────┐
│ AI Model│            │ Database │
│ .process│            │ .add_    │
│ _ticket │            │ ticket   │
└─────────┘            └──────────┘
```

## Database Relationships

```
┌──────────────────────────────────────┐
│           TICKETS TABLE               │
├──────────────────────────────────────┤
│ id                INTEGER PRIMARY KEY │──┐
│ ticket_text       TEXT NOT NULL      │  │
│ category          TEXT NOT NULL      │  │ 1:N
│ recommended_solution TEXT NOT NULL   │  │
│ timestamp         TEXT NOT NULL      │  │
│ confidence_score  REAL               │  │
└──────────────────────────────────────┘  │
                                           │
                  ┌────────────────────────┘
                  │
                  ▼
        ┌─────────────────────┐
        │  CATEGORY STATS     │
        │  (Computed View)    │
        ├─────────────────────┤
        │ category   COUNT    │
        │ networking   42     │
        │ login_issues 31     │
        │ performance  28     │
        │ billing      15     │
        │ other        19     │
        └─────────────────────┘
```

## AI Model Pipeline

```
┌────────────────────────────────────────────────────────────┐
│                    TICKET AI CLASS                          │
└─────┬──────────────────────────────────┬───────────────────┘
      │                                  │
      ▼                                  ▼
┌──────────────────┐            ┌──────────────────┐
│  Classifier      │            │  Generator       │
│  Pipeline        │            │  Pipeline        │
├──────────────────┤            ├──────────────────┤
│ Model: BART-MNLI │            │ Model: DistilGPT2│
│ Task: Zero-shot  │            │ Task: Text-gen   │
│ Device: CPU/GPU  │            │ Device: CPU/GPU  │
└────────┬─────────┘            └────────┬─────────┘
         │                               │
         ▼                               ▼
┌──────────────────┐            ┌──────────────────┐
│ classify_ticket()│            │ generate_        │
│ Input: Text      │            │ solution()       │
│ Output:          │            │ Input: Text +    │
│   - Category     │            │        Category  │
│   - Confidence   │            │ Output: Solution │
└──────────────────┘            └──────────────────┘
         │                               │
         └───────────┬───────────────────┘
                     ▼
            ┌────────────────┐
            │ process_ticket │
            │ Combined method│
            └────────────────┘
```

## File Dependencies

```
main.py
├── imports: database.py
├── imports: model.py
├── imports: utils.py
└── calls: load_model(), TicketDatabase()

app.py (Streamlit)
├── imports: database.py
├── imports: model.py
├── imports: utils.py
└── uses: @st.cache_resource for model loading

model.py
├── imports: transformers (HuggingFace)
├── imports: torch (PyTorch)
└── implements: TicketAI class

database.py
├── imports: sqlite3
└── implements: TicketDatabase class

utils.py
├── imports: dotenv
├── imports: logging
└── implements: helper functions
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   LOCAL DEPLOYMENT                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌────────────────┐         ┌─────────────────┐        │
│  │ Virtual Env    │         │ Data Directory  │        │
│  │ - Python 3.10+ │         │ - tickets.db    │        │
│  │ - Dependencies │         │ - logs/         │        │
│  └────────────────┘         └─────────────────┘        │
│                                                          │
│  ┌────────────────┐         ┌─────────────────┐        │
│  │ Model Cache    │         │ Environment     │        │
│  │ - BART-MNLI    │         │ - .env file     │        │
│  │ - DistilGPT2   │         │ - HF_TOKEN      │        │
│  │ (~500MB)       │         │ - LOG_LEVEL     │        │
│  └────────────────┘         └─────────────────┘        │
│                                                          │
│  ┌──────────────────────────────────────────┐          │
│  │ Running Processes                         │          │
│  │ - Streamlit Server (port 8501)           │          │
│  │ - OR CLI commands (one-time execution)   │          │
│  └──────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────┐
│          SECURITY LAYERS                     │
├─────────────────────────────────────────────┤
│                                              │
│ 1. Input Layer                               │
│    ├─ Validation (length, format)           │
│    ├─ Sanitization                           │
│    └─ Type checking                          │
│                                              │
│ 2. Application Layer                         │
│    ├─ Environment variables (.env)           │
│    ├─ No hardcoded secrets                   │
│    └─ Parameterized SQL queries              │
│                                              │
│ 3. Data Layer                                │
│    ├─ Local SQLite (file-based)              │
│    ├─ No external network calls              │
│    └─ Controlled file permissions            │
│                                              │
│ 4. Model Layer                               │
│    ├─ Local model inference                  │
│    ├─ No API calls                           │
│    └─ Cached models (read-only)              │
│                                              │
└─────────────────────────────────────────────┘
```

## Scalability Considerations

```
Current Architecture (Single User)
├── SQLite database (file-based)
├── Local model inference
└── Single Streamlit instance

Potential Scalability Path
├── PostgreSQL/MySQL (multi-user)
├── Model serving (FastAPI/Flask)
├── Load balancer
├── Redis caching
└── Containerization (Docker/K8s)
```

---

**This architecture provides a solid foundation for both learning and production deployment!**
