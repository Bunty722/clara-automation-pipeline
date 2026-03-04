# Clara Automation Pipeline — Demo Call → Retell Agent

## Overview

This project implements an **end-to-end automation pipeline** that converts demo call transcripts into a **Retell AI agent configuration**, and later updates the configuration based on onboarding calls.

The system is built entirely using **zero-cost tools** and is designed to be **reproducible, automated, and versioned**.

---

# Architecture

Demo Call Pipeline:

Demo Transcript
↓
Gemini Extraction
↓
Account Memo JSON
↓
Agent Spec Generator
↓
Retell Agent Draft

Onboarding Pipeline:

Onboarding Transcript
↓
Gemini Extraction
↓
Updates JSON
↓
Apply Updates
↓
Memo v2
↓
Agent Spec v2
↓
Changelog

Automation Layer:

n8n Workflow
↓
FastAPI Endpoint
↓
Pipeline Execution

---

# Technologies Used

Python – core pipeline
FastAPI – API endpoints
n8n – automation workflow
Gemini API – transcript extraction
Docker – running n8n locally

All tools used in this project operate on **free tiers**.

---

# Project Structure

clara-automation-pipeline

dataset
├ demo_calls
└ onboarding_calls

outputs
└ accounts
└ rapidfix_001
├ v1
│ ├ memo.json
│ └ agent_spec.json
└ v2
├ memo.json
├ agent_spec.json
└ changes.json

scripts
├ extract_account_memo.py
├ extract_onboarding_updates.py
├ apply_onboarding_updates.py
├ generate_agent_spec.py
└ api_server.py

workflows
└ n8n_pipeline.json

.env.example
README.md

---

# Setup Instructions

## 1 Install Python Environment

Create environment

conda create -n clara-pipeline python=3.10
conda activate clara-pipeline

Install dependencies

pip install fastapi uvicorn python-dotenv google-genai

---

## 2 Configure Gemini API

Create a `.env` file in project root.

Example:

GEMINI_API_KEY=your_api_key_here

---

## 3 Run API Server

Navigate to scripts folder

python api_server.py

Server will start on

http://localhost:8000

---

## 4 Run n8n Automation

Start n8n using Docker:

docker run -it --rm -p 5678:5678 -v C:\n8n-data:/home/node/.n8n n8nio/n8n

Open browser:

http://localhost:5678

Import workflow:

workflows/n8n_pipeline.json

---

# Example Outputs

## Account Memo v1

Generated from demo transcript.

outputs/accounts/rapidfix_001/v1/memo.json

## Agent Spec v1

Initial Retell agent configuration.

outputs/accounts/rapidfix_001/v1/agent_spec.json

## Account Memo v2

Updated configuration after onboarding call.

outputs/accounts/rapidfix_001/v2/memo.json

## Changelog

Version diff between v1 and v2.

outputs/accounts/rapidfix_001/v2/changes.json

---

# Limitations

Current version processes one account at a time.

Future improvements could include:

Batch processing multiple accounts
Dashboard for account management
Direct Retell API integration

---

# Demo

A short Loom video demonstrates:

Running the n8n workflow
Generating v1 agent configuration
Updating to v2 after onboarding

---

# Author

Garaga Venkat Kalyan Ram

AI / ML Engineer
