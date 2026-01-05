import os
import json
from kafka import KafkaConsumer, KafkaProducer


def main():
    broker = os.getenv("KAFKA_BROKER")
    if not broker:
        raise RuntimeError("KAFKA_BROKER env var not set")

    consumer = KafkaConsumer(
        "agentflow",
        bootstrap_servers=broker,
        value_deserializer=lambda x: json.loads(x.decode())
    )

    producer = KafkaProducer(
        bootstrap_servers=broker,
        value_serializer=lambda v: json.dumps(v).encode()
    )

    for msg in consumer:
        flow = msg.value
        steps = flow.get("steps", [])

        for step in steps:
            producer.send(
                step["executor"],
                {
                    "exec_id": flow["exec_id"],
                    "step": step
                }
            )


if __name__ == "__main__":
    main()
