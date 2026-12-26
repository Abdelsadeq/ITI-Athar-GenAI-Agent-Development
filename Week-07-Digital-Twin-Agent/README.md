# Week 07 — Build a Digital Twin

## Project Overview

A personal AI Digital Twin built using Python, OpenAI API, and Gradio.

The chatbot answers questions about my public professional profile and supports simulated notification requests.

The agent loop is implemented in plain Python without using an agent framework.

## Features

- Answers questions using verified professional information from `profile.json`.
- Uses two custom tools: `lookup_profile` and `request_notification`.
- Implements hand-written JSON schemas for both tools.
- Validates tool arguments and executes only allowlisted tools.
- Uses a maximum iteration limit to prevent endless tool calls.
- Provides a web-based chat interface using Gradio.
- Simulates notifications without sending real messages.

## Project Structure

| File | Description |
|---|---|
| `app.py` | Gradio web interface |
| `agent.py` | Custom Python agent loop |
| `tools.py` | Tool implementations and JSON schemas |
| `profile.json` | Public professional information |
| `requirements.txt` | Required Python libraries |

## Installation

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a local `.env` file:

```dotenv
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=gpt-6-luna
```

## Run the Application

Start the Gradio interface:

```bash
python app.py
```

Open the local URL displayed in the terminal.

To use the command-line version:

```bash
python agent.py
```

## Testing Results

| Test | Result |
|---|---|
| Known professional fact | Passed |
| Unknown personal fact | Passed |
| Notification simulation | Passed |
| Local Gradio interface | Passed |

All three core agent scenarios were tested successfully.

## Design Decisions

The project uses a custom Python agent loop instead of an agent framework to make tool execution easier to understand and control.

Only allowlisted tools can run, and all tool arguments are validated before execution.

## Limitations

- The chatbot uses only the available professional profile information.
- Each message is currently processed independently without conversation history.
- Notification requests are simulated; no real push notifications are sent.
- Public deployment to Hugging Face Spaces is planned but has not been completed.

## Security

API keys are stored in environment variables and excluded from Git using `.gitignore`. The project uses only public professional information.

## Author

**Abdelsadeq Khamis Abdelsadeq**

GitHub: [@Abdelsadeq](https://github.com/Abdelsadeq)