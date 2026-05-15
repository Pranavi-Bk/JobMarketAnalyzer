"""
Simplified Kafka Streaming Consumer (Real-Time Processing)
Processes job postings from Kafka and saves to MySQL
"""

import json
from datetime import datetime
from kafka import KafkaConsumer
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import pymysql
import re
from config import KAFKA_CONFIG, MYSQL_CONFIG, SKILLS_POOL, ANALYSIS_CONFIG


class SimplifiedJobAnalyzer:
    """Real-time processor using Kafka Consumer"""

    def __init__(self):
        self.consumer = None
        self.vader_analyzer = SentimentIntensityAnalyzer()
        self.total_processed = 0

    # =========================
    # Kafka Connection
    # =========================
    def create_kafka_consumer(self):
        print("🔌 Connecting to Kafka...")

        try:
            self.consumer = KafkaConsumer(
                KAFKA_CONFIG['topic_name'],
                bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
                value_deserializer=lambda v: json.loads(v.decode('utf-8')),
                group_id=KAFKA_CONFIG['group_id'],
                auto_offset_reset='latest',
                enable_auto_commit=True
            )

            print(f"✅ Connected to Kafka topic: {KAFKA_CONFIG['topic_name']}")
            return True

        except Exception as e:
            print(f"❌ Kafka connection error: {e}")
            return False

    # =========================
    # Sentiment Analysis
    # =========================
    def analyze_sentiment(self, text):
        if not text:
            return 0.0, "Neutral"

        scores = self.vader_analyzer.polarity_scores(text)
        compound = scores['compound']

        if compound >= ANALYSIS_CONFIG['sentiment_threshold']['positive']:
            return compound, "Positive"
        elif compound <= ANALYSIS_CONFIG['sentiment_threshold']['negative']:
            return compound, "Negative"
        else:
            return compound, "Neutral"

    # =========================
    # Skill Extraction
    # =========================
    def extract_skills(self, text):
        if not text:
            return []

        text_lower = text.lower()
        found = []

        for skill in SKILLS_POOL:
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, text_lower):
                found.append(skill)

        return found

    # =========================
    # MySQL Connection
    # =========================
    def get_mysql_connection(self):
        try:
            return pymysql.connect(
                host=MYSQL_CONFIG['host'],
                port=MYSQL_CONFIG['port'],
                user=MYSQL_CONFIG['user'],
                password=MYSQL_CONFIG['password'],
                database=MYSQL_CONFIG['database']
            )
        except Exception as e:
            print(f"❌ MySQL connection error: {e}")
            return None

    # =========================
    # Main Message Processing
    # =========================
    def process_message(self, message):
        conn = self.get_mysql_connection()
        if not conn:
            return

        cursor = conn.cursor()

        try:
            job = message.value

            # Real-time timestamp
            current_time = datetime.now()

            # Sentiment
            sentiment_score, sentiment_label = self.analyze_sentiment(
                job.get('job_description', '')
            )

            # Skills
            skills = self.extract_skills(job.get('job_description', ''))

            # Insert into jobs table (REAL-TIME timestamp)
            cursor.execute("""
                INSERT INTO jobs
                (company, role, location, salary, job_description, skills, posted_date, source)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                job['company'],
                job['role'],
                job['location'],
                float(job['salary']),
                job['job_description'],
                ','.join(skills),
                current_time,   # ✅ REAL-TIME FIX
                job['source']
            ))

            job_id = cursor.lastrowid

            # Insert sentiment
            cursor.execute("""
                INSERT INTO sentiment_analysis
                (job_id, company, role, sentiment_score, sentiment_label)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                job_id,
                job['company'],
                job['role'],
                sentiment_score,
                sentiment_label
            ))

            # Insert skills
            for skill in skills:
                cursor.execute("""
                    INSERT INTO skill_demand
                    (skill_name, job_id, company, role)
                    VALUES (%s, %s, %s, %s)
                """, (
                    skill,
                    job_id,
                    job['company'],
                    job['role']
                ))

            conn.commit()
            self.total_processed += 1

            print(f"✅ {self.total_processed} | {job['company']} - {job['role']} | Sentiment: {sentiment_label}")

        except Exception as e:
            conn.rollback()
            print(f"❌ Processing error: {e}")

        finally:
            cursor.close()
            conn.close()

    # =========================
    # Start Consumer
    # =========================
    def start_consuming(self):
        if not self.create_kafka_consumer():
            return

        print("\n🚀 Real-Time Job Processor Started")
        print("Press Ctrl+C to stop\n")

        try:
            for message in self.consumer:
                self.process_message(message)

        except KeyboardInterrupt:
            print("\n🛑 Stopped by user")

        finally:
            if self.consumer:
                self.consumer.close()
                print("✅ Kafka consumer closed")


# =========================
# Entry Point
# =========================
def main():
    analyzer = SimplifiedJobAnalyzer()
    analyzer.start_consuming()


if __name__ == "__main__":
    main()
