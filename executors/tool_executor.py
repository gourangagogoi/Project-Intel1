import os
import json
from kafka import KafkaConsumer
from state.execution_store import save_execution


def main():
    broker = os.getenv("KAFKA_BROKER")
    if not broker:
        raise RuntimeError("KAFKA_BROKER env var not set")

    consumer = KafkaConsumer(
        "tool",
        bootstrap_servers=broker,
        value_deserializer=lambda x: json.loads(x.decode())
    )

    for msg in consumer:
        data = msg.value
        output = f"Tool executed: {data['step']['name']}"
        save_execution(data["exec_id"], data["step"]["name"], "done", output)


if __name__ == "__main__":
    main()
