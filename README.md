# AI Systems Portfolio

Five production-minded AI/data projects, each in its own folder and ready to publish on GitHub.

| Project | What it is |
| --- | --- |
| `AtlasRAG` | Production RAG API with ingestion, retrieval, citations, and health checks. |
| `MemoMate` | LLM chatbot scaffold with SQLite-backed long-term memory. |
| `FlowForge` | Data pipeline project with extract, validate, transform, and load stages. |
| `PulsePredict` | Live prediction service with training script, model artifact, and FastAPI endpoint. |
| `OpsPilot` | AI agent for business workflow automation with tool routing and audit logs. |

## Quick Start

Each project is self-contained:

```powershell
cd .\AtlasRAG
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

See each project README for project-specific commands.

## GitHub

This folder is structured as a monorepo. After local validation, create a GitHub repository and push:

```powershell
git init
git add .
git commit -m "Build AI systems portfolio"
gh repo create ai-systems-portfolio --public --source . --remote origin --push
```

