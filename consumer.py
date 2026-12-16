from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "inventory",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    group_id="inventory-analysis",
    value_deserializer=lambda v: json.loads(
        v.decode("utf-8")
    )
)

#상품별 기준 재고량
standard_stock = {
    "검정 티셔츠 M": 50,
    "흰색 티셔츠 M": 30,
    "청바지 S": 20
}

#발주 판단 기준
threshold = 3

print("실시간 재고 분석 시작")

for message in consumer:
    data = message.value

    product = data["product"]
    stock = data["stock"]
    standard = standard_stock[product]

    shortage = max(0, standard - stock)

    print("-" * 40)
    print(f"상품명: {product}")
    print(f"기준 재고: {standard}개")
    print(f"현재 재고: {stock}개")
    print(f"부족 수량: {shortage}개")

    if shortage >= threshold:
        print(f"발주 필요: {shortage}개")
    else:
        print("발주 불필요")