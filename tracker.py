import json
from confluent_kafka import Consumer

consumer = Consumer({'bootstrap.servers': 'localhost:9092', 'group.id': 'order-tracker', 'auto.offset.reset': 'earliest'})

consumer.subscribe(["orders"])

print("Consumer is running and subscribed to orders topic.")

while True:
    msg = consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    
    value = msg.value().decode("utf-8")
    try:
        order = json.loads(value)
        print(f"Received order: {order['quantity']} x {order['item']} from {order['user']}")
    except json.JSONDecodeError:
        print(f"⚠️ Skipping non-JSON message: {value}")
