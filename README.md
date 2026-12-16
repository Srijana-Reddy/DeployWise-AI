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
## Log Processing and AI Analysis

### Member 3 – Log Processing + AI Analysis

Implemented deployment log processing and AI-powered failure analysis using Groq and Hindsight memory.

### Features

- **Log Processing:** Processes deployment logs.
- **Error Extraction:** Identifies errors and failures.
- **Warning Extraction:** Identifies warnings and deprecated configurations.
- **Infrastructure Change Detection:** Detects server, database, Kubernetes, and other infrastructure changes.
- **Groq AI Analysis:** Explains possible root causes and downstream effects.
- **Hindsight Integration:** Uses previously recalled deployment memories during AI analysis.

### Files

- `log_processor.py` – Processes logs and extracts errors, warnings, and infrastructure changes.
- `ai_analysis.py` – Connects Groq AI with Hindsight memories to analyze deployment failures.

### Testing

Successfully tested:

1. Error Extraction – PASS
2. Warning Extraction – PASS
3. Infrastructure Change Detection – PASS
4. Hindsight Memory Recall – PASS
5. Groq AI Root Cause Analysis – PASS
6. Downstream Impact Analysis – PASS

### Configuration

Add the following environment variable to your local `.env` file:

- `GROQ_API_KEY`

Do not commit `.env` or expose API keys publicly.