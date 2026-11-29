from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'shiftup-events',
    bootstrap_servers=['20.219.168.118:9093'],
    security_protocol='SASL_PLAINTEXT',
    sasl_mechanism='SCRAM-SHA-512',
    sasl_plain_username='shiftup',
    sasl_plain_password='Hackathon@467',
    value_deserializer=lambda x: json.loads(x.decode('utf-8')),
    auto_offset_reset='earliest',
    enable_auto_commit=True
)

print("ShiftUp Kafka Connected!")

try:
    for message in consumer:
        print("Received Data:", message.value)

except KeyboardInterrupt:
    print("Consumer stopped")

finally:
    consumer.close()