import json
import os
from kafka import KafkaProducer

_producer = None

def get_producer():
    global _producer
    if _producer is None:
        broker = os.getenv("KAFKA_BROKER")
        if not broker:
            raise RuntimeError("KAFKA_BROKER env var not set")

        _producer = KafkaProducer(
            bootstrap_servers=broker,
            value_serializer=lambda v: json.dumps(v).encode()
        )
    return _producer


def submit_flow(flow: dict):
    producer = get_producer()
    producer.send("agentflow", flow)
