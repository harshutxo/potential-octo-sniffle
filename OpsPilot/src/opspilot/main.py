from fastapi import FastAPI

from .agent import AgentDecision, OpsPilotAgent, WorkflowRequest

app = FastAPI(title="OpsPilot", version="0.1.0")
agent = OpsPilotAgent()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/run", response_model=AgentDecision)
def run_workflow(payload: WorkflowRequest) -> AgentDecision:
    return agent.run(payload)

