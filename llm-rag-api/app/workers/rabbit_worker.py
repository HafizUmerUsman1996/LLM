# Worker that reads jobs and generates embeddings -> stores vectors
import pika
import os
import json
from app.services.embedding_service import create_embeddings
from app.services.vector_service import store_vector
from app.db.mongo import load_file_content


RABBIT_URL = os.getenv("RABBIT_URL", "amqp://guest:guest@localhost:5672/")
params = pika.URLParameters(RABBIT_URL)
conn = pika.BlockingConnection(params)
channel = conn.channel()
channel.queue_declare(queue='embedding_jobs', durable=True)




def callback(ch, method, properties, body):
data = json.loads(body)
file_id = data.get('file_id')
print('Worker got job for', file_id)


text = load_file_content(file_id)
# For large docs: chunking needed — simplified here
import asyncio
emb = asyncio.get_event_loop().run_until_complete(create_embeddings(text))


# store
asyncio.get_event_loop().run_until_complete(store_vector(file_id, emb, {"file_id": file_id}))


ch.basic_ack(delivery_tag=method.delivery_tag)


channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue='embedding_jobs', on_message_callback=callback)
print('Rabbit worker started...')
channel.start_consuming()