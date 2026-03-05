# Clara Automation Pipeline

### Demo Call → Retell Agent Draft → Onboarding Updates

This project implements a **zero-cost automation pipeline** that converts demo call transcripts into a **Retell AI agent configuration**, and later updates that configuration based on onboarding calls.

The system automatically:

1. Extracts structured business information from demo calls
2. Generates a **Retell Agent Draft Specification**
3. Applies onboarding updates
4. Produces **versioned agent configurations (v1 → v2)**
5. Tracks configuration changes with a changelog

The pipeline is designed to be **automated, reproducible, and scalable**, while strictly using **free-tier tools**.

---

# Architecture

## Demo Call Pipeline

```
Demo Transcript
      ↓
Gemini Extraction
      ↓
Account Memo JSON
      ↓
Agent Spec Generator
      ↓
Retell Agent Draft (v1)
```

## Onboarding Pipeline

```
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
```

## Automation Layer

```
n8n Workflow
      ↓
FastAPI Endpoint
      ↓
Pipeline Execution
```

The automation layer allows the entire pipeline to run **end-to-end using a single workflow execution**.

---

# Technologies Used

| Technology        | Purpose                                  |
| ----------------- | ---------------------------------------- |
| Python            | Core pipeline scripts                    |
| FastAPI           | API server to trigger pipeline           |
| n8n               | Workflow automation orchestrator         |
| Google Gemini API | Extract structured data from transcripts |
| Docker            | Running n8n locally                      |
| JSON              | Structured data storage                  |

All components are **free-tier compatible**, satisfying the assignment's zero-cost constraint.

---

# Project Structure

```
clara-automation-pipeline
│
├── dataset
│   ├── demo_calls
│   └── onboarding_calls
│
├── outputs
│   └── accounts
│       └── rapidfix_001
│           ├── v1
│           │   ├── memo.json
│           │   └── agent_spec.json
│           │
│           └── v2
│               ├── memo.json
│               ├── agent_spec.json
│               └── changes.json
│
├── scripts
│   ├── extract_account_memo.py
│   ├── extract_onboarding_updates.py
│   ├── apply_onboarding_updates.py
│   ├── generate_agent_spec.py
│   └── api_server.py
│
├── workflows
│   └── n8n_pipeline.json
│
├── .env.example
└── README.md
```

---

# Setup Instructions

## 1. Clone Repository

```
git clone https://github.com/YOUR_USERNAME/clara-automation-pipeline.git
cd clara-automation-pipeline
```

---

# 2. Create Python Environment

Using conda:

```
conda create -n clara-pipeline python=3.10
conda activate clara-pipeline
```

Install dependencies:

```
pip install fastapi uvicorn python-dotenv google-genai
```

---

# 3. Configure Gemini API

Create a `.env` file in the project root.

Example:

```
GEMINI_API_KEY=your_api_key_here
```

The pipeline uses this API key to extract structured information from transcripts.

---

# 4. Start the API Server

Navigate to the scripts folder:

```
cd scripts
```

Run:

```
python api_server.py
```

Server will start at:

```
http://localhost:8000
```

Test in browser:

```
http://localhost:8000
```

You should see:

```
{"message":"Clara Automation Pipeline API running"}
```

---

# 5. Start n8n Automation

Run n8n using Docker:

```
docker run -it --rm -p 5678:5678 -v C:\n8n-data:/home/node/.n8n n8nio/n8n
```

Open in browser:

```
http://localhost:5678
```

Import the workflow:

```
workflows/n8n_pipeline.json
```

---

# Running the Pipeline

Once the workflow is loaded in n8n:

1. Click **Execute Workflow**
2. n8n calls the FastAPI endpoint
3. The pipeline automatically:

   * Extracts account data
   * Generates agent configuration
   * Saves outputs

---

# Output Artifacts

The pipeline produces structured outputs per account.

### v1 Outputs (Demo Call)

```
outputs/accounts/<account_id>/v1/
```

Files:

```
memo.json
agent_spec.json
```

### v2 Outputs (After Onboarding)

```
outputs/accounts/<account_id>/v2/
```

Files:

```
memo.json
agent_spec.json
changes.json
```

---

# Versioning and Change Tracking

The pipeline maintains configuration history.

Example:

```
v1 → Initial agent configuration
v2 → Updated configuration after onboarding
```

`changes.json` records differences between versions.

---

# Retell Agent Draft

The generated **Agent Spec JSON** contains:

* Agent name
* Voice configuration
* System prompt
* Business hours flow
* After-hours flow
* Call transfer rules
* Emergency handling logic

This specification can be imported into **Retell AI** to create the conversational agent.

---

# Limitations

Current version processes **one account at a time**.

Possible future improvements:

* Batch processing for multiple accounts
* UI dashboard for account management
* Direct Retell API integration
* Automated dataset ingestion

---

# Demo

A Loom demo video demonstrates:

1. Running the n8n workflow
2. Generating the v1 agent configuration
3. Updating the agent to v2 after onboarding

---

# Author

Garaga Venkat Kalyan Ram

AI / ML Engineer
