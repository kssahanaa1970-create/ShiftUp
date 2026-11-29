from kafka import KafkaProducer
import json
import time
import random
from datetime import datetime

producer = KafkaProducer(
    bootstrap_servers=['20.219.168.118:9093'],
    security_protocol='SASL_PLAINTEXT',
    sasl_mechanism='SCRAM-SHA-512',
    sasl_plain_username='shiftup',
    sasl_plain_password='YOUR_ACTUAL_PASSWORD',
    value_serializer=lambda x: json.dumps(x).encode('utf-8')
)

print("ShiftUp Kafka Producer Started!")

try:
    while True:
        event = {
            "vehicle_count": random.randint(800, 2000),
            "average_speed": random.randint(15, 65),
            "location": "Chennai",
            "timestamp": datetime.now().isoformat(),
            "event_type": "traffic_update"
        }

        producer.send('shiftup-events', value=event)
        producer.flush()

        print("Sent:", event)
        time.sleep(2)

except KeyboardInterrupt:
    print("Producer stopped")

finally:
    producer.close()