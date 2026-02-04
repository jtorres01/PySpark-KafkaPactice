from kafka import KafkaProducer
import json
import time


 
def send_messages(id):
    producer = KafkaProducer(
    bootstrap_servers= "localhost:9092",
    retries=5,
    request_timeout_ms=20000,
    linger_ms=10,
    value_serializer=lambda v: json.dumps(v).encode('utf-8'),
    api_version=(0, 11)
    )

    for i in range(5):
        event = {'id': id}
        producer.send('test-topic', value=event)
        print(f'Sent: {event} ',i)

    print("Stopping producer...")

    producer.flush()
    

if __name__ == "__main__":
    send_messages("Hello Kafka")
