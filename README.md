
# AI Agent Framework

A minimal AI Agent Framework focused on understanding **agent orchestration** and **event-driven backend design**.

This project avoids existing agent libraries and builds the core mechanics from first principles using Kafka and containerized services.

---

## Overview

Workflows are submitted as a list of steps and published into Kafka for asynchronous orchestration.

```

Client → API → Kafka → (Orchestrator → Executors)

````

The API and messaging backbone are fully operational.  
Worker services are implemented but currently disabled during lifecycle stabilization.

---

## What Works

- REST API for workflow submission
- Request validation and schema enforcement
- Kafka-based event publishing
- Fully Dockerized setup (no local dependencies)

---

## How to Run (Dev Mode)

**Requirements:** Docker Desktop

```bash
cd ai-agent-framework
````

```bash
echo "KAFKA_BROKER=kafka:9092" > .env
echo "STATE_DB=/data/AI-AGENT.db" >> .env
```

```bash
docker compose up --build
```

Open:

```
http://localhost:8000/docs
```

> Only the API, Kafka, and Zookeeper services are expected to be running.

---

## Submit a Workflow

```bash
curl -X POST http://localhost:8000/run \
-H "Content-Type: application/json" \
-d '{
  "steps": [
    { "name": "search", "executor": "tool" }
  ]
}'
```

A `200 OK` response confirms successful submission.

---

## Status

Orchestrator and executor services are implemented but intentionally disabled while stabilizing long-running consumers.

---

## Intent

This project demonstrates **how agent frameworks are designed internally**, not how they are consumed.

```

