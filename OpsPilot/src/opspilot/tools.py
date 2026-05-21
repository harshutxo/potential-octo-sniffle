from dataclasses import dataclass


@dataclass
class ToolResult:
    tool: str
    status: str
    detail: str


def route_ticket(priority: str, team: str) -> ToolResult:
    return ToolResult("route_ticket", "success", f"Routed {priority} ticket to {team}")


def flag_invoice(invoice_id: str, reason: str) -> ToolResult:
    return ToolResult("flag_invoice", "success", f"Flagged invoice {invoice_id}: {reason}")


def create_follow_up(account_id: str, message: str) -> ToolResult:
    return ToolResult("create_follow_up", "success", f"Created follow-up for {account_id}: {message}")

