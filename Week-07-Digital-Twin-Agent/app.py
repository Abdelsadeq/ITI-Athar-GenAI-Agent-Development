
"""Gradio interface for the Digital Twin Agent."""

import gradio as gr
from agent import run_agent


def chat(message, history):
    """Return the Digital Twin's response."""
    return run_agent(message)


demo = gr.ChatInterface(
    fn=chat,
    title="Abdelsadeq | AI Digital Twin",
    description=(
        "Ask about Abdelsadeq's professional background, "
        "research interests, education, teaching, and projects. "
        "You can also request a simulated notification."
    ),
    examples=[
        "What are Abdelsadeq's research interests?",
        "What is Abdelsadeq's educational background?",
        "What are his technical skills?",
        "What is Abdelsadeq's favorite football team?",
        'Send Abdelsadeq a notification saying "Hello!"',
    ],
)


if __name__ == "__main__":
    demo.launch()
