# Real-Time Order Tracking System

A simple **real-time order tracking system** built with **Apache Kafka**, **Python**, and **Docker**. This project demonstrates producing and consuming JSON messages in a streaming data pipeline.  

---

## Features

- **Producer:** Python script generates orders with `order_id`, `user`, `item`, and `quantity` and sends them as JSON messages to Kafka.  
- **Consumer:** Python script subscribes to the `orders` topic, reads messages in real-time, and prints order details.  
- **Kafka Cluster:** Runs locally using Docker Compose in KRaft mode (no ZooKeeper).  
- **Error Handling:** Consumer gracefully handles invalid JSON messages.  

---

## Technologies

- Apache Kafka  
- Python (`confluent-kafka`)  
- Docker & Docker Compose  
- JSON  

---

## Setup

1. **Clone the repository**
```bash
git clone <repo-url>
cd <repo-folder>

```

2. **Start Kafka cluster
```bash
docker compose up -d
```

3. **Run the Producer
```bash
python producer.py
```

4. **Run the Consumer
```bash
python consumer.py
```
