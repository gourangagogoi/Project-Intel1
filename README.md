AI Agent Framework

This project is a minimal AI Agent Framework built to understand how agentic workflows are orchestrated in a distributed system.

Instead of using existing agent libraries (CrewAI, AutoGen, n8n), everything is built from first principles using Kafka-based messaging and service separation.

The focus is on architecture and execution flow, not UI or prompt engineering.

What it does

Accepts workflows as a list of steps

Publishes workflow events through Kafka

Routes steps to executor services

Tracks execution state

Runs fully inside Docker

How it works (conceptually)
Client → API → Kafka → Orchestrator → Executors → State


Each component is isolated and communicates only via messages.

How to run
Requirements

Docker Desktop
(No local Python, Kafka, or dependencies needed)

Steps
git clone <repo-url>
cd ai-agent-framework

echo "KAFKA_BROKER=kafka:9092" > .env
echo "STATE_DB=/data/agentflowx.db" >> .env

docker compose up --build


Open:

http://localhost:8000/docs

Submitting a workflow (Example)
curl -X POST http://localhost:8000/run \
-H "Content-Type: application/json" \
-d '{
  "steps": [
    { "name": "search", "executor": "tool" },
    { "name": "analyze", "executor": "ml" }
  ]
}'
 