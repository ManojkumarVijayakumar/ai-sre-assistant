# AI SRE Assistant

An AI agent for Site Reliability Engineers, built with Google ADK (Agent Development Kit) and Gemini. It reads alerts, summarizes incidents, suggests likely root causes and recommends safe runbook steps. It never executes actions on its own: every step requires human approval.

## Why

On-call engineers lose time gathering context during incidents. This agent speeds up triage while keeping humans in control, applying SRE principles (reliability, observability, safety) to agentic AI.

## Architecture

User (on-call engineer) -> ADK Agent (Gemini 2.0 Flash) -> Tools: get_alert_details (reads alert data) and suggest_runbook (returns runbook steps, marked as requiring human approval).

## Tech stack

Python, Google ADK, Gemini, Google Cloud (planned deployment on Cloud Run).

## Run locally

```bash
git clone https://github.com/ManojkumarVijayakumar/ai-sre-assistant.git
cd ai-sre-assistant
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp sre_agent/.env.example sre_agent/.env
adk web
```

Add your Gemini API key from aistudio.google.com to sre_agent/.env (never commit it). Open the local URL, select sre_agent and try: "Triage the 5xx_spike alert".

## Roadmap

Connect real alerts from Prometheus / Cloud Monitoring, read logs from Cloud Logging, create Jira / ServiceNow tickets, add a multi-agent setup (triage agent + remediation agent), and deploy to Cloud Run.

## Author

Manojkumar Vijayakumar, Site Reliability Engineer
