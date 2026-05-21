from pydantic import BaseModel, Field

from .tools import ToolResult, create_follow_up, flag_invoice, route_ticket


class WorkflowRequest(BaseModel):
    workflow_type: str = Field(..., examples=["support", "invoice", "account"])
    text: str
    account_id: str = "unknown"


class AgentDecision(BaseModel):
    intent: str
    rationale: str
    actions: list[dict[str, str]]


class OpsPilotAgent:
    def run(self, request: WorkflowRequest) -> AgentDecision:
        text = request.text.lower()
        results: list[ToolResult]

        if request.workflow_type == "invoice" or "overdue" in text:
            results = [flag_invoice(request.account_id, "payment risk or overdue language detected")]
            intent = "invoice_risk"
        elif "urgent" in text or "down" in text:
            results = [route_ticket("high-priority", "support-escalations")]
            intent = "support_escalation"
        else:
            results = [create_follow_up(request.account_id, "Send standard next-step email")]
            intent = "account_follow_up"

        return AgentDecision(
            intent=intent,
            rationale="Matched workflow signals against business rules and selected the safest tool.",
            actions=[result.__dict__ for result in results],
        )

