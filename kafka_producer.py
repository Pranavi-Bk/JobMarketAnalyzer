"""
Kafka Producer for Job Market Sentiment Analyzer
Continuously generates job postings and streams them to Kafka
"""

import json
import time
from datetime import datetime
from kafka import KafkaProducer
from kafka.errors import KafkaError
from mock_data_generator import JobPostingGenerator
from config import KAFKA_CONFIG, DATA_GENERATION

class JobKafkaProducer:
    """Streams job postings to Kafka"""
    
    def __init__(self):
        self.producer = None
        self.generator = JobPostingGenerator()
        self.total_sent = 0
        
    def create_producer(self):
        """Create Kafka producer connection"""
        try:
            print("🔌 Connecting to Kafka...")
            self.producer = KafkaProducer(
                bootstrap_servers=KAFKA_CONFIG['bootstrap_servers'],
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                acks='all',  # Wait for all replicas to acknowledge
                retries=3,
                max_in_flight_requests_per_connection=1
            )
            print(f"✅ Connected to Kafka at {KAFKA_CONFIG['bootstrap_servers']}")
            return True
        except Exception as e:
            print(f"❌ Error connecting to Kafka: {e}")
            print("\n⚠️  Make sure Kafka and ZooKeeper are running!")
            print("   Run these commands in separate terminals:")
            print("   1. Start ZooKeeper: .\\bin\\windows\\zookeeper-server-start.bat .\\config\\zookeeper.properties")
            print("   2. Start Kafka: .\\bin\\windows\\kafka-server-start.bat .\\config\\server.properties")
            return False
    
    def send_job_posting(self, job_posting):
        """Send a single job posting to Kafka"""
        try:
            # Remove sentiment_hint before sending (only for internal testing)
            job_data = job_posting.copy()
            if 'sentiment_hint' in job_data:
                del job_data['sentiment_hint']
            
            # Send to Kafka
            future = self.producer.send(
                KAFKA_CONFIG['topic_name'],
                value=job_data
            )
            
            # Wait for send to complete
            record_metadata = future.get(timeout=10)
            
            self.total_sent += 1
            
            # Print confirmation
            print(f"✅ Sent Job #{self.total_sent}: {job_data['company']} - {job_data['role']} - {job_data['salary']} LPA")
            print(f"   📍 Topic: {record_metadata.topic} | Partition: {record_metadata.partition} | Offset: {record_metadata.offset}")
            
            return True
            
        except KafkaError as e:
            print(f"❌ Kafka Error: {e}")
            return False
        except Exception as e:
            print(f"❌ Error sending job: {e}")
            return False
    
    def send_batch(self, batch_size=5):
        """Generate and send a batch of job postings"""
        print(f"\n📦 Generating batch of {batch_size} job postings...")
        
        jobs = self.generator.generate_batch(batch_size)
        
        success_count = 0
        for job in jobs:
            if self.send_job_posting(job):
                success_count += 1
            time.sleep(0.5)  # Small delay between jobs
        
        print(f"\n✅ Batch complete: {success_count}/{batch_size} jobs sent successfully")
        return success_count
    
    def start_streaming(self, interval_seconds=None, total_batches=None):
        """
        Start continuous streaming of job postings
        
        Args:
            interval_seconds: Seconds between batches (default from config)
            total_batches: Total batches to send (None = infinite)
        """
        if not self.create_producer():
            return
        
        interval = interval_seconds or DATA_GENERATION['interval_seconds']
        batch_size = DATA_GENERATION['batch_size']
        
        print("\n" + "="*70)
        print("🚀 Starting Kafka Producer - Job Market Data Streaming")
        print("="*70)
        print(f"📊 Configuration:")
        print(f"   • Topic: {KAFKA_CONFIG['topic_name']}")
        print(f"   • Batch Size: {batch_size} jobs")
        print(f"   • Interval: {interval} seconds")
        print(f"   • Total Batches: {'Infinite' if total_batches is None else total_batches}")
        print("="*70)
        print("\n⌨️  Press Ctrl+C to stop streaming\n")
        
        batch_count = 0
        
        try:
            while True:
                batch_count += 1
                
                print(f"\n{'='*70}")
                print(f"🔄 Batch #{batch_count} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"{'='*70}")
                
                self.send_batch(batch_size)
                
                if total_batches and batch_count >= total_batches:
                    print(f"\n✅ Completed {total_batches} batches. Stopping...")
                    break
                
                print(f"\n⏳ Waiting {interval} seconds before next batch...")
                print(f"📊 Total jobs sent so far: {self.total_sent}")
                
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Streaming stopped by user (Ctrl+C)")
        except Exception as e:
            print(f"\n❌ Error during streaming: {e}")
        finally:
            self.close()
    
    def close(self):
        """Close Kafka producer connection"""
        if self.producer:
            print("\n🔌 Closing Kafka producer...")
            self.producer.flush()
            self.producer.close()
            print("✅ Kafka producer closed")
            print(f"\n📊 Final Statistics:")
            print(f"   • Total jobs sent: {self.total_sent}")
            print(f"   • Topic: {KAFKA_CONFIG['topic_name']}")


def test_producer():
    """Test producer by sending a few jobs"""
    print("="*70)
    print("🧪 Testing Kafka Producer")
    print("="*70)
    
    producer = JobKafkaProducer()
    
    # Send 3 test batches with 3 jobs each
    producer.start_streaming(interval_seconds=5, total_batches=3)


def main():
    """Main function - start continuous streaming"""
    producer = JobKafkaProducer()
    
    # Start streaming with default config settings
    producer.start_streaming()


if __name__ == "__main__":
    # For testing: send limited batches
    # test_producer()
    
    # For production: continuous streaming
    main()