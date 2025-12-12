from kafka import KafkaProducer
import json
import os


KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
producer = KafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP,
value_serializer=lambda v: json.dumps(v).encode('utf-8'))


TOPIC = "doc_uploaded"


def publish_doc_event(payload: dict):
producer.send(TOPIC, payload)
producer.flush()