# Clara AI Voice Agent Automation Pipeline

## Overview

This project implements an automated pipeline that converts client call conversations into deployable AI voice agent configurations.

The system processes two types of inputs:

1. **Demo Calls**
2. **Onboarding Calls**

It generates structured business logic and agent prompts used to configure Clara's AI voice agents.

The pipeline demonstrates how unstructured conversations can be transformed into operational AI systems.

---

# Architecture

The system follows a two-stage pipeline:

Demo Call → Extract Information → Generate Agent v1
Onboarding Call → Apply Updates → Generate Agent v2 → Changelog

---

# Project Structure

```
clara
├ dataset
│  ├ demo_calls
│  └ onboarding_calls
│
├ scripts
│  ├ extract_demo.py
│  ├ generate_agent.py
│  ├ update_onboarding.py
│  └ utils.py
│
├ outputs
│  └ accounts
│      └ <account_id>
│          ├ v1
│          ├ v2
│          └ changelog.md
│
├ run_pipeline.py
└ process_onboarding.py
```

---

# Pipeline A: Demo Call → Preliminary Agent (v1)

Input:

```
dataset/demo_calls/*.txt
```

Steps:

1. Parse transcript
2. Extract operational information
3. Generate structured Account Memo JSON
4. Generate AI Agent configuration
5. Store results under `/outputs/accounts/<account_id>/v1`

Outputs:

* memo.json
* agent.json

---

# Pipeline B: Onboarding Call → Agent Update (v2)

Input:

```
dataset/onboarding_calls/*.txt
```

Steps:

1. Load existing v1 account memo
2. Extract updates from onboarding transcript
3. Apply configuration updates
4. Regenerate agent configuration
5. Generate changelog

Outputs:

* updated memo.json
* updated agent.json
* changelog.md

---

# How to Run

### Step 1 — Generate v1 agents

```
python run_pipeline.py
```

### Step 2 — Apply onboarding updates

```
python process_onboarding.py
```

---

# Key Design Decisions

* Rule-based extraction to satisfy zero-cost constraint
* Versioned agent configurations (v1 → v2)
* Explicit handling of missing information
* Structured JSON schemas for reproducibility
* Clean modular pipeline

---

# Future Improvements

With production access this system could be improved by:

* Automatic transcription using Whisper
* LLM-based information extraction
* Database storage for account records
* Automated Retell API agent creation
* Workflow orchestration using n8n

---
## Demo

A Streamlit interface is included to interactively generate agents from transcripts.

Run:

streamlit run app.py

# Author

Muskan Kumari
Branch: AIML
REG NO: 229310155
