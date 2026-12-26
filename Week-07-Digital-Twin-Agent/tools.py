
"""Tools for the Digital Twin Agent."""

import json
from pathlib import Path


PROFILE_PATH = Path(__file__).parent / "profile.json"

ALLOWED_SECTIONS = [
    "full_name",
    "public_name",
    "professional_title",
    "short_bio",
    "affiliations",
    "education",
    "research_interests",
    "teaching",
    "selected_publications",
    "selected_projects",
    "technical_skills",
    "website",
]


# Tool 1: Look up public profile information
def lookup_profile(section: str) -> dict:
    if not isinstance(section, str):
        return {"error": "Section must be a string."}

    if section not in ALLOWED_SECTIONS:
        return {
            "found": False,
            "message": "This information is not available in the public profile.",
        }

    with PROFILE_PATH.open("r", encoding="utf-8") as file:
        profile = json.load(file)

    value = profile.get(section)

    if value is None or value == "" or value == []:
        return {
            "found": False,
            "message": "No information is available for this section.",
        }

    return {
        "found": True,
        "section": section,
        "data": value,
        "source": profile.get("website", "Public professional profile"),
    }


# Tool 2: Request a notification
def request_notification(message: str) -> dict:
    if not isinstance(message, str):
        return {"error": "Message must be a string."}

    message = message.strip()

    if not message or len(message) > 200:
        return {
            "success": False,
            "message": "Notification must contain 1–200 characters.",
        }

    # Public demo: simulate notification only.
    # No real push service is called.
    return {
        "success": True,
        "mode": "simulation",
        "message": "Notification request simulated successfully.",
    }


# Hand-written JSON schemas for the model
TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "lookup_profile",
            "description": (
                "Retrieve verified public professional profile facts. "
                "Choose the relevant profile section."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "section": {
                        "type": "string",
                        "enum": ALLOWED_SECTIONS,
                        "description": "Profile section to retrieve.",
                    }
                },
                "required": ["section"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "request_notification",
            "description": (
                "Request a notification to the profile owner. "
                "The public demo simulates sending only."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "message": {
                        "type": "string",
                        "minLength": 1,
                        "maxLength": 200,
                        "description": "Short notification message.",
                    }
                },
                "required": ["message"],
                "additionalProperties": False,
            },
        },
    },
]


# Only these functions may be executed by the agent.
ALLOWED_TOOLS = {
    "lookup_profile": lookup_profile,
    "request_notification": request_notification,
}
