# DeployWise-AI
AI-Powered DevOps Pipeline Agent using Hindsight memory.

# DeployWise AI 🚀

## AI-Powered DevOps Pipeline Agent

DeployWise AI is an AI-powered DevOps assistant
that learns from historical deployment failures
and helps identify potential deployment risks.

## Problem

DevOps teams repeatedly experience build failures,
deployment failures and infrastructure changes
that can affect dependent services.

## Proposed Solution

Our agent analyzes deployment logs, recalls
historical incidents through Hindsight and
generates risk assessments and recommendations.

## Main Features

- Deployment history analysis
- Build failure detection
- Infrastructure change analysis
- Hindsight memory integration
- AI root cause analysis
- Deployment risk assessment
- Downstream impact identification
- Human feedback and memory updates

## Technology Stack

- Python
- Streamlit
- Hindsight Cloud
- Groq API
- GitHub

## Architecture

User Input
    ↓
Log Processor
    ↓
Hindsight Recall
    ↓
AI Analysis
    ↓
Risk Assessment
    ↓
Dashboard
    ↓
Hindsight Retain

## Team Structure

Member 1: Team Lead and Integration
Member 2: Hindsight Memory
Member 3: AI and Log Processing
Member 4: Dashboard and Risk Prediction
Member 5: Testing and Documentation

## Installation

Create virtual environment:

python -m venv venv

Activate on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Create .env using .env.example.

Run application:

streamlit run app.py

## Security

Never upload API credentials or production secrets.

## Project Status

Initial integration framework under development.

