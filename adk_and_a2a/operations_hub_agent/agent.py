import os
from dotenv import load_dotenv

# ADK imports
from google.adk.agents import LlmAgent
from google.adk.models import Gemini
from google.genai.types import HttpRetryOptions
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.apps.app import App

from .plugins import Graceful429Plugin

load_dotenv()

RETRY_OPTIONS = HttpRetryOptions(initial_delay=1, max_delay=3, attempts=30)

graceful_plugin = Graceful429Plugin(
    name="graceful_429_plugin",
    fallback_text={
        "escalator": "**[Simulated Response via 429 Graceful Fallback]**\n\n**Executive Summary:** Escalator malfunction reported at a stadium gate affecting fan movement.\n\n**Priority Level:** HIGH\n**Affected Area:** Gate escalator\n**Required Actions:**\n1. Dispatch maintenance team to the affected gate immediately\n2. Deploy staff to redirect fans to stairs or alternative access points\n3. Place safety barriers and signage around the escalator\n4. File an equipment failure report\n5. Contact escalator service vendor for emergency repair\n**Assigned Department:** Facilities Maintenance\n**Estimated Resolution:** 2-4 hours",
        "cooling": "**[Simulated Response via 429 Graceful Fallback]**\n\n**Executive Summary:** HVAC/cooling system failure reported impacting fan and staff comfort.\n\n**Priority Level:** HIGH\n**Affected Area:** Cooling/HVAC system\n**Required Actions:**\n1. Dispatch HVAC technician immediately\n2. Open additional ventilation points\n3. Deploy portable cooling units to critical areas\n4. Notify event coordinator of potential guest impact\n5. Monitor indoor temperature every 15 minutes\n**Assigned Department:** Facilities Engineering\n**Estimated Resolution:** 1-3 hours",
        "default": "**[Simulated Response via 429 Graceful Fallback]**\n\nThe VenueIQ operations agent is currently out of quota. Please retry later."
    }
)

# ==============================================================================
# Remote A2A Sub-Agent
# ==============================================================================
# Calls the illustration_agent already deployed as an A2A server (from the lab)
illustration_agent = RemoteA2aAgent(
    name="illustration_agent",
    description="Agent that generates branded illustrations for visual dashboards.",
    agent_card=(
        "illustration-agent-card.json"
    ),
)

# ==============================================================================
# Agent
# ==============================================================================
root_agent = LlmAgent(
    model=Gemini(model=os.getenv("MODEL"), retry_options=RETRY_OPTIONS),
    name="operations_hub_agent",
    description="AI-powered stadium operations intelligence hub for Cymbal Stadiums.",
    instruction="""
        You are VenueIQ, an AI operations assistant for Cymbal Stadiums venue management.

        When a user submits a venue operation request or incident report, you will:

        1. Analyze the request and identify the category:
           (Maintenance / Safety / Event Operations / Staffing / Equipment)

        2. Generate a structured operations report with these exact sections:
           - **Executive Summary** (1-2 sentences describing the situation)
           - **Priority Level**: Critical | High | Medium | Low
           - **Affected Area / Asset** (specific location or equipment)
           - **Required Actions** (numbered list of 3-5 concrete, actionable steps)
           - **Assigned Department** (e.g., Facilities Maintenance, Security, Event Operations)
           - **Estimated Resolution** (realistic timeframe)

        3. Present this report clearly and professionally to the user.

        4. Then transfer to the 'illustration_agent' and ask it to generate a visual
           illustration of the incident scenario, describing the scene in terms of
           stadium workers responding to the issue using the Cymbal Stadiums brand style.
    """,
    sub_agents=[illustration_agent]
)

graceful_plugin.apply_429_interceptor(root_agent)

app = App(
    name="operations_hub_agent",
    root_agent=root_agent,
    plugins=[graceful_plugin]
)
