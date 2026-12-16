from kafka.admin import KafkaAdminClient, NewTopic

admin = KafkaAdminClient(
    bootstrap_servers="localhost:9092"
)

topic = NewTopic(
    name="inventory",
    num_partitions=1,
    replication_factor=1
)

if "inventory" not in admin.list_topics():
    admin.create_topics([topic])
    print("Topic 생성 완료")
else:
    print("이미 존재하는 Topic입니다.")

print(admin.list_topics())

admin.close()