# DeployWise-AI

## AI-Powered DevOps Pipeline Agent Using Hindsight Memory

### Member 5 - Software Testing

Testing demonstration covers:
- Homepage loading
- Login button response
- Input validation
- Output verification
- Error handling
- UI testing

Note: These are sample demonstration results, not verified tests of the complete application.

### Run the testing demonstration

```bash
python3 member5_testing.py
```
# DeployWise AI 🚀

## AI-Powered DevOps Pipeline Agent

DeployWise AI is an AI-powered DevOps assistant that learns from historical deployment failures, analyzes deployment logs, predicts deployment risks, and provides actionable recommendations before production deployment.

## Problem Statement

DevOps teams frequently experience build failures, deployment failures, and infrastructure changes that can affect dependent services.

Identifying potential risks before deployment and learning from previous failures can help teams make better deployment decisions.

## Proposed Solution

DeployWise AI analyzes deployment logs, retrieves historical incidents using Hindsight Memory, performs AI-powered root cause analysis, and predicts deployment risks using Machine Learning.

It provides a centralized dashboard to understand deployment health and potential issues.

## Main Features

- Deployment log analysis
- Error and warning detection
- Infrastructure change detection
- Hindsight memory integration
- AI-powered root cause analysis
- Machine Learning deployment risk prediction
- Risk score and risk level assessment
- Downstream impact analysis
- Human feedback and memory updates

## Technology Stack

- Python
- Streamlit
- Machine Learning
- Scikit-learn
- Hindsight Cloud
- Groq API
- Pandas
- Git and GitHub

## System Architecture

User Uploads Deployment Log
↓
Log Processing
↓
Hindsight Memory Recall
↓
Machine Learning Risk Prediction
↓
Groq AI Analysis
↓
Deployment Risk Dashboard
↓
Feedback and Hindsight Memory Retention

## Project Modules

### 1. Hindsight Memory Integration

Stores and retrieves historical deployment failures using Hindsight Cloud.

**Features**
- Retain: Stores deployment errors, root causes, and solutions.
- Recall: Retrieves previously stored deployment experiences.
- Reflect: Generates insights from previous deployment experiences.

**Files**
- `hindsight_memory.py` – Hindsight memory operations.

**Configuration**

Add these environment variables to your local `.env` file:

- `HINDSIGHT_API_KEY`
- `HINDSIGHT_BASE_URL`
- `HINDSIGHT_BANK_ID`

### 2. Log Processing and AI Analysis

Processes deployment logs and generates AI-powered failure analysis.

**Features**
- Error and failure extraction
- Warning detection
- Information log extraction
- Infrastructure change detection
- Root cause analysis
- Downstream impact analysis
- Historical memory-based recommendations

**Files**
- `log_processor.py` – Processes logs and identifies deployment events.
- `ai_analysis.py` – Uses Groq AI and historical memories to analyze deployment failures.

**Configuration**

Add the following environment variable to `.env`:

- `GROQ_API_KEY`

### 3. Machine Learning Risk Prediction

Predicts potential deployment risks using a Machine Learning model.

**Features**
- Deployment risk score
- Risk level classification
- Prediction of potential deployment failure
- Analysis of deployment-related features

**Files**
- `risk_prediction.py` – Predicts deployment risk.
- `train_model.py` – Trains the Machine Learning model.
- `risk_model.pkl` – Saved trained model.

**Note:** Starter/demo training data must be distinguished from real production deployment data. Model predictions should be evaluated using representative historical deployment records before production use.

### 4. Streamlit Dashboard

Provides an interactive interface for users to upload deployment logs, view analysis, and understand deployment risks.

**File**
- `app.py` – Main Streamlit application.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Srijana-Reddy/DeployWise-AI.git
cd DeployWise-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your required API credentials:

```env
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_BASE_URL=https://api.hindsight.ai
HINDSIGHT_BANK_ID=deploywise-memory
GROQ_API_KEY=your_groq_api_key
```

Never commit `.env` or expose API credentials publicly.

### 6. Run the Application

```bash
streamlit run app.py
```

## Team Structure

- Member 1: Team Lead and Integration
- Member 2: Hindsight Memory
- Member 3: Log Processing and AI Analysis
- Member 4: Dashboard and Risk Prediction
- Member 5: Testing and Documentation

## Security

- Store API keys in environment variables.
- Never upload `.env` to GitHub.
- Do not expose production credentials.
- Validate deployment logs before processing.

## Project Status

DeployWise AI is under development, with Hindsight Memory integration and log processing tested. Machine Learning risk prediction and AI analysis are being integrated into the complete application.

## Future Enhancements

- Integration with CI/CD pipelines.
- Real-time deployment monitoring.
- Improved risk prediction using real deployment history.
- Automated deployment recommendations.
- Advanced infrastructure dependency analysis.

## Contributors

Developed as a collaborative team project focused on AI-powered DevOps automation.
