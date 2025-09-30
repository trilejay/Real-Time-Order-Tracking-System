import json
import uuid
from confluent_kafka import Producer

producer = Producer({'bootstrap.servers': 'localhost:9092'})

def delivery_report(err, msg):
    if err:
        print(f"Delivery report error: {err}")
    else:
        print(f"Delivered {msg.value().decode('utf-8')}")
        print(f"Delivered to {msg.topic()} : partition {msg.partition()} : at offset {msg.offset()}")
order = {
    "order_id": str(uuid.uuid4()),
    "user": "ilejay_justin",
    "item": "chicken bowl",
    "quantity": 1
}

# Convert JSON to kafka bytesß
value = json.dumps(order).encode("utf-8")

producer.produce(topic="orders", value=value, callback=delivery_report)

producer.flush()