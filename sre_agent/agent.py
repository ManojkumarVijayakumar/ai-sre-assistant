"""AI SRE Assistant - ADK agent for alert triage and safe runbook suggestions."""

from google.adk.agents import Agent

# Sample data for now. Roadmap: Cloud Monitoring, Prometheus, Cloud Logging.
SAMPLE_ALERTS = {
    "high_cpu": "CPU above 90 percent for 10 min on web-01 after deploy v2.3.1",
    "5xx_spike": "HTTP 5xx rate 12 percent on api-gateway, DB connection errors in logs",
    "disk_full": "Disk usage 95 percent on /var on db-02, log rotation failing",
}

RUNBOOKS = {
    "cpu": ["Check recent deploys", "Inspect top processes", "Consider rollback"],
    "database": ["Check DB connection pool", "Check DB CPU and locks", "Restart pool if safe"],
    "disk": ["Find largest files", "Fix log rotation", "Expand volume if needed"],
}


def get_alert_details(alert_name: str) -> dict:
    """Returns details for a known alert (high_cpu, 5xx_spike, disk_full)."""
    if alert_name in SAMPLE_ALERTS:
        return {"status": "success", "details": SAMPLE_ALERTS[alert_name]}
    return {"status": "error", "message": f"No alert named {alert_name}"}


def suggest_runbook(issue_type: str) -> dict:
    """Suggests runbook steps for cpu, database or disk. Never executes them."""
    steps = RUNBOOKS.get(issue_type.lower(), ["Escalate to the on-call engineer"])
    return {"status": "success", "steps": steps, "note": "Requires human approval"}


root_agent = Agent(
    name="sre_assistant",
    model="gemini-2.0-flash",
    description="Helps SREs triage alerts and suggest safe runbook steps.",
    instruction=(
        "You are an SRE assistant. Use get_alert_details to read an alert, "
        "summarize the incident, suggest a likely root cause, then use suggest_runbook. "
        "Never claim to have executed any action; always ask for human approval."
    ),
    tools=[get_alert_details, suggest_runbook],
)
