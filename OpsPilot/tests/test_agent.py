from src.opspilot.agent import OpsPilotAgent, WorkflowRequest


def test_agent_routes_urgent_support():
    decision = OpsPilotAgent().run(
        WorkflowRequest(workflow_type="support", text="Urgent: portal is down", account_id="acct_1")
    )
    assert decision.intent == "support_escalation"
    assert decision.actions[0]["tool"] == "route_ticket"

