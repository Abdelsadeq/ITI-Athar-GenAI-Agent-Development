# ITI Athar Initiative | Generative AI & Agent Development

Welcome to my GitHub repository for the **Generative AI & Agent Development** track of the **Athar Initiative**, organized by the Information Technology Institute (ITI) in collaboration with the Egyptian Ministry of Higher Education and Scientific Research.

This repository contains my weekly assignments, practical exercises, and hands-on projects completed throughout the training program.

## About the Initiative

The Athar Initiative aims to support university faculty members and teaching assistants in developing practical technology skills, encouraging innovation, and applying modern technologies in education and research.

## Training Track

**Generative AI & Agent Development**

The track focuses on understanding Generative AI technologies, working with APIs and language models, and developing practical AI-powered applications.

## Weekly Assignments

Each assignment is organized in a separate folder to keep projects independent, easy to review, and simple to maintain.

| Week | Assignment | Description | Status |
|---|---|---|---|
| 01 | [Working with a Public REST API Using Python](Week-01-REST-API/) | Building a Python application using a public weather API, JSON parsing, custom classes, and secure environment variables. | Completed |
| 02 | [Generative AI in Your Department](Week-02-GenAI-Academic-Advising/) | Designing an AI-powered academic advising assistant for course registration, GPA monitoring, and graduation planning. | Completed |
| 03 | [Your First API Call](Week-03-First-API-Call/) | Connecting to OpenAI and Gemini APIs, tracking token usage, estimating costs, and comparing responses. | Completed |
| 04 | [Build It with Copilot, Then Critique It](Week-04-Copilot-Code-Critique/) | Developing a GPA calculator with GitHub Copilot, identifying a numerical bug, fixing it, and verifying the solution through unit tests. | Completed |
| 05 | [Design a RAG and Multi-Agent Solution](Week-05-RAG-Multi-Agent-Design/) | Designing a RAG assistant for course policies and a Writer–Reviewer multi-agent workflow for exam questions. | Completed |
| 07 | [Build a Digital Twin](Week-07-Digital-Twin-Agent/) | Building a personal AI agent using Python, OpenAI Function Calling, custom tools, and a Gradio interface. | In Progress |

*The table will be updated as new assignments are completed.*

## Repository Structure

```text
ITI-Athar-GenAI-Agent-Development/
│
├── README.md
├── .gitignore
│
├── Week-01-REST-API/
│   └── Python REST API Assignment
│
├── Week-02-GenAI-Academic-Advising/
│   └── Academic Advising Use-Case Brief
│
├── Week-03-First-API-Call/
│   ├── first_api_call.py
│   ├── requirements.txt
│   ├── README.md
│   └── outputs/
│       ├── openai_output.txt
│       └── gemini_output.txt
│
├── Week-04-Copilot-Code-Critique/
│   ├── gpa_calculator.py
│   ├── gpa_calculator_original.py
│   ├── test_gpa_calculator.py
│   ├── specification.md
│   ├── copilot_prompts.md
│   └── critique.md
│
├── Week-05-RAG-Multi-Agent-Design/
│   └── Week-05-RAG-Multi-Agent-Design-Abdelsadeq-Khamis-Abdelsadeq.pdf
│
└── Week-07-Digital-Twin-Agent/
    ├── app.py
    ├── agent.py
    ├── tools.py
    ├── profile.json
    ├── requirements.txt
    ├── README.md
    └── .gitignore
```

## Skills and Technologies

The assignments provide practical experience in:

- Python programming, REST API integration, and JSON data processing.
- Object-oriented programming and reusable Python modules.
- Generative AI applications in education and academic advising.
- Prompt engineering and working with language model APIs.
- Token usage monitoring and API cost estimation.
- AI-assisted development using GitHub Copilot.
- Code review, debugging, unit testing, and regression testing.
- Retrieval-Augmented Generation (RAG), embeddings, and vector databases.
- Multi-agent workflows, agent roles, and review loops.
- AI model selection, cost analysis, and risk assessment.
- AI agent development using Python and OpenAI Function Calling.
- Custom tool development, JSON schemas, argument validation, and tool allowlists.
- Agent iteration limits and safe tool execution.
- Building interactive AI applications using Gradio.
- Secure API key management and data privacy.
- Git and GitHub for version control and project organization.

## Assignment Documentation

Depending on the requirements, each assignment folder may contain:

- Python source code and project files.
- A dedicated README with setup instructions.
- Required dependencies and configuration examples.
- Reports, specifications, or PDF submissions.
- AI prompts and code critique reports.
- Unit tests and validation results.
- System architecture and conceptual workflow designs.
- Sample outputs and execution screenshots.

**Security:** API keys, `.env` files, and virtual environments are excluded from version control. No sensitive credentials or real student data should be uploaded to GitHub.

## Current Project — Week 07 Digital Twin

The Digital Twin is a Gradio chatbot that answers questions using a public professional profile.

**Implemented:**
- Public professional profile stored in JSON.
- Two custom tools: profile lookup and notification request.
- Hand-written tool schemas and argument validation.
- Custom Python agent loop without an agent framework.
- Tool allowlist and fixed iteration limit.
- Local Gradio interface.
- Successful tests for known facts, missing facts, and simulated notifications.

**Remaining:**
- Measure and document response time.
- Demonstrate one approved real push notification privately.
- Attempt deployment to Hugging Face Spaces.
- Add the public demo URL if deployment succeeds.

## Author

**Abdelsadeq Khamis Abdelsadeq**

GitHub: [@Abdelsadeq](https://github.com/Abdelsadeq)

---

*Documenting my learning journey through the ITI Athar Initiative, one assignment at a time.*