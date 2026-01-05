# AI Agent Framework

A **minimal AI Agent Framework** built to explore how **agentic workflows** are orchestrated in a **distributed system**.

This project intentionally avoids existing agent frameworks (CrewAI, AutoGen, n8n) and focuses on **first-principles system design** using **Kafka** and **containerized services**.

---

## Overview

The framework accepts workflows as a **sequence of steps**.  
Each step is routed **asynchronously** to an executor through Kafka.

Client → API → Kafka → Orchestrator → Executors → State

yaml
Copy code

The emphasis is on **message flow and service boundaries**, not UI or prompt engineering.

---

## Features

- Workflow submission via REST API  
- Kafka-based orchestration  
- Clear separation of API, orchestration, and execution  
- Dockerized setup with no local dependencies  
- Simple execution state tracking  

---

## How to Run

### Requirements

- Docker Desktop  
- *(No local Python, Kafka, or other dependencies required)*

---

### Setup & Start

```bash
git clone <your-repo-url>
cd ai-agent-framework

echo "KAFKA_BROKER=kafka:9092" > .env
echo "STATE_DB=/data/agentflowx.db" >> .env

docker compose up --build
API Docs
Open in browser:

bash
Copy code
http://localhost:8000/docs
Submitting a Workflow
bash
Copy code
curl -X POST http://localhost:8000/run \
  -H "Content-Type: application/json" \
  -d '{
    "steps": [
      { "name": "search", "executor": "tool" },
      { "name": "analyze", "executor": "ml" }
    ]
  }'
