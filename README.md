# DeployWise-AI
AI-Powered DevOps Pipeline Agent using Hindsight memory.

## Hindsight Memory Integration

### Member 2 – Hindsight Memory Engineer

Implemented Hindsight Cloud memory integration for storing and learning from deployment failures.

### Features

- **Retain:** Stores deployment errors, root causes, and solutions.
- **Recall:** Retrieves previously stored deployment failures.
- **Reflect:** Generates useful lessons from previous deployment experiences.

### Files

- `hindsight_memory.py` – Hindsight memory operations.
- `app.py` – Interactive menu to store, recall, and reflect on failures.

### Testing

Successfully tested all three memory operations:

1. Store Failure – PASS
2. Recall Failure – PASS
3. Reflect on Failures – PASS

### Configuration

Configure the following environment variables in a local `.env` file:

- `HINDSIGHT_API_KEY`
- `HINDSIGHT_BASE_URL`
- `HINDSIGHT_BANK_ID`

Do not commit `.env` or expose API keys publicly.
