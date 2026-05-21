# Contributing

## Local Checks

Run tests inside each project folder:

```powershell
pip install -r requirements.txt
pytest -q
```

## Project Standards

- Keep each project independently runnable.
- Add or update tests when behavior changes.
- Keep secrets out of the repo and use `.env.example` for configuration examples.

