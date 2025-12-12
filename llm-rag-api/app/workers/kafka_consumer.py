# Kafka consumer that receives doc_uploaded and pushes job to RabbitMQ
from kafka import KafkaConsumer
import json
import os
import pika


KAFKA_BOOTSTRAP = os.getenv("KAFKA_BOOTSTRAP", "localhost:9092")
consumer = KafkaConsumer('doc_uploaded', bootstrap_servers=KAFKA_BOOTSTRAP,
value_deserializer=lambda v: json.loads(v.decode('utf-8')))


RABBIT_URL = os.getenv("RABBIT_URL", "amqp://guest:guest@localhost:5672/")
params = pika.URLParameters(RABBIT_URL)
conn = pika.BlockingConnection(params)
channel = conn.channel()
channel.queue_declare(queue='embedding_jobs', durable=True)


for msg in consumer:
data = msg.value
# Publish to RabbitMQ for worker
channel.basic_publish(exchange='', routing_key='embedding_jobs', body=json.dumps(data), properties=pika.BasicProperties(delivery_mode=2))
print('Forwarded to RabbitMQ:', data)