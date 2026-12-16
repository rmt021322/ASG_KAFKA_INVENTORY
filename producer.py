from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(
        v, ensure_ascii=False
    ).encode("utf-8")
)

inventory_data = [ #실제 입출고와 연결된 현재 재고량
    {"product": "검정 티셔츠 M", "stock": 50},
    {"product": "검정 티셔츠 M", "stock": 25},
    {"product": "검정 티셔츠 M", "stock": 27},
    {"product": "흰색 티셔츠 M", "stock": 30},
    {"product": "청바지 S", "stock": 12},
    {"product": "검정 티셔츠 M", "stock": 55}
]

for data in inventory_data:
    producer.send("inventory", value=data).get(timeout=10)

    print("데이터 전송:", data)

    time.sleep(2)

producer.close()