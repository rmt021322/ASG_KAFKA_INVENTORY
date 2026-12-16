# 실시간 재고 분석 및 발주 지원 시스템

## 1. 프로젝트 소개

Apache Kafka를 활용하여 실시간으로 재고 데이터를 수집하고, 상품별 기준 재고량과 현재 재고량을 비교하여 발주 필요 여부 및 필요 수량을 출력하는 프로그램입니다.

학점은행제 빅데이터개론 과제 실습을 목적으로 제작하였습니다.

## 2. 개발 환경

- Windows
- Visual Studio Code
- Python 3.9.13
- OpenJDK 21
- Apache Kafka 4.4.0
- kafka-python 3.0.13

## 3. 프로젝트 구성

- setup.py : Kafka Topic 생성
- producer.py : 재고 데이터 생성 및 전송
- consumer.py : 재고 데이터 수신 및 분석
- requirements.txt : Python 라이브러리 목록

## 4. 설치 방법

### 4-1. Java 설치

Java 21 JDK를 다운로드하여 설치합니다.

https://adoptium.net/temurin/releases/?version=21

설치 시 PATH 및 JAVA_HOME 환경변수를 설정합니다.
설치 후 터미널을 재실행하고 버전을 확인합니다.

```bash
java -version
```

### 4-2. Apache Kafka 설치

Apache Kafka 공식 홈페이지에서 4.4.0 바이너리 파일을 다운로드합니다.

https://kafka.apache.org/downloads/

다운로드 파일 : kafka_2.13-4.4.0.tgz

압축을 해제하고 C:\kafka 경로에 배치합니다.

### 4-3. Python 가상환경 및 라이브러리 설치

프로젝트 폴더에서 Git Bash 터미널을 실행합니다.

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

## 5. 실행 방법

### 5-1. Kafka 초기 설정

CMD(Command Prompt) 터미널에서 실행합니다.

```cmd
cd /d C:\kafka
bin\windows\kafka-storage.bat random-uuid
```

출력된 클러스터 ID를 UUID 부분에 입력합니다.

```cmd
bin\windows\kafka-storage.bat format --standalone -t UUID -c config\server.properties
```

초기 설정은 최초 실행 시 한 번만 진행합니다.

### 5-2. Kafka 서버 실행

```cmd
cd /d C:\kafka
set KAFKA_HEAP_OPTS=-Xmx1G -Xms1G
bin\windows\kafka-server-start.bat config\server.properties
```

서버 실행 중에는 해당 터미널을 종료하지 않습니다.

### 5-3. Topic 생성

프로젝트 폴더의 Git Bash 터미널에서 실행합니다.

```bash
source .venv/Scripts/activate
python setup.py
```

### 5-4. Consumer 실행

```bash
python consumer.py
```

### 5-5. Producer 실행

새로운 Git Bash 터미널에서 실행합니다.

```bash
source .venv/Scripts/activate
python producer.py
```

Consumer 화면에서 실시간 재고 분석 결과를 확인합니다.

## 6. 분석 기준

- 상품별 기준 재고량 설정
- 기준 재고량과 현재 재고량 비교
- 부족 수량이 3개 이상이면 발주 필요 수량 출력
- 부족 수량이 3개 미만이면 발주 불필요 출력

## 7. 참고 사항

- 실제 기업의 재고 데이터가 아닌 가상의 데이터를 사용합니다.
- 실제 발주가 이루어지지는 않습니다.
- Windows 환경을 기준으로 구현하였습니다.
- Kafka 실행 시 wmic 관련 오류를 방지하기 위해
  KAFKA_HEAP_OPTS를 직접 설정합니다.

## 8. 참고 자료

- Apache Kafka Quickstart
  https://kafka.apache.org/quickstart/
- Eclipse Adoptium
  https://adoptium.net/
