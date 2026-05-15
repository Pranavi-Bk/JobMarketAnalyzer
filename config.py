# Configuration File for Job Market Sentiment Analyzer
# All settings in one place for easy management

# ================================
# MySQL Database Configuration
# ================================
MYSQL_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'Pranavi',  # Your MySQL password
    'database': 'job_market_db'
}

# Database connection string for SQLAlchemy
DATABASE_URL = f"mysql+pymysql://{MYSQL_CONFIG['user']}:{MYSQL_CONFIG['password']}@{MYSQL_CONFIG['host']}:{MYSQL_CONFIG['port']}/{MYSQL_CONFIG['database']}"

# ================================
# Kafka Configuration
# ================================
KAFKA_CONFIG = {
    'bootstrap_servers': ['localhost:9092'],
    'topic_name': 'job-postings',
    'group_id': 'job-market-consumer-group',
    'auto_offset_reset': 'latest'
}

# ================================
# Spark Configuration
# ================================
SPARK_CONFIG = {
    'app_name': 'JobMarketSentimentAnalyzer',
    'master': 'local[*]',  # Use all available cores
    'kafka_package': 'org.apache.spark:spark-sql-kafka-0-10_2.13:3.5.0'
}

# ================================
# Data Generation Settings
# ================================
DATA_GENERATION = {
    'interval_seconds': 30,  # Generate new job posting every 30 seconds
    'batch_size': 5  # Number of jobs to generate per batch
}

# ================================
# Company and Role Lists
# ================================
COMPANIES = [
    'TCS', 'Infosys', 'Wipro', 'HCL', 'Tech Mahindra',
    'Amazon', 'Google', 'Microsoft', 'Meta', 'Apple',
    'Flipkart', 'Swiggy', 'Zomato', 'Paytm', 'PhonePe',
    'Accenture', 'Cognizant', 'Capgemini', 'IBM', 'Oracle'
]

JOB_ROLES = [
    'Data Analyst', 'Data Scientist', 'Machine Learning Engineer',
    'Software Engineer', 'Java Developer', 'Python Developer',
    'Frontend Developer', 'Backend Developer', 'Full Stack Developer',
    'DevOps Engineer', 'Cloud Engineer', 'Database Administrator',
    'Business Analyst', 'Product Manager', 'QA Engineer'
]

LOCATIONS = [
    'Bangalore', 'Hyderabad', 'Pune', 'Chennai', 'Mumbai',
    'Delhi', 'Noida', 'Gurgaon', 'Kolkata', 'Remote'
]

# Skills pool for extraction
SKILLS_POOL = [
    'Python', 'Java', 'JavaScript', 'React', 'Angular', 'Node.js',
    'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis',
    'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes',
    'TensorFlow', 'PyTorch', 'Scikit-learn', 'Pandas', 'NumPy',
    'Git', 'Jenkins', 'CI/CD', 'Agile', 'Scrum',
    'REST API', 'Microservices', 'Machine Learning', 'Deep Learning',
    'Data Visualization', 'Tableau', 'Power BI', 'Excel'
]

# ================================
# Salary Ranges (in LPA - Lakhs Per Annum)
# ================================
SALARY_RANGES = {
    'Data Analyst': (4, 12),
    'Data Scientist': (8, 25),
    'Machine Learning Engineer': (10, 30),
    'Software Engineer': (5, 18),
    'Java Developer': (4, 15),
    'Python Developer': (5, 16),
    'Frontend Developer': (4, 14),
    'Backend Developer': (5, 17),
    'Full Stack Developer': (6, 20),
    'DevOps Engineer': (6, 22),
    'Cloud Engineer': (7, 24),
    'Database Administrator': (5, 15),
    'Business Analyst': (4, 12),
    'Product Manager': (10, 35),
    'QA Engineer': (3, 10)
}

# ================================
# Sentiment Keywords
# ================================
POSITIVE_KEYWORDS = [
    'exciting opportunity', 'competitive salary', 'great benefits',
    'work-life balance', 'innovative', 'cutting-edge', 'growth opportunity',
    'collaborative environment', 'flexible hours', 'amazing team',
    'employee-friendly', 'career advancement', 'learning opportunities'
]

NEUTRAL_KEYWORDS = [
    'looking for', 'seeking candidates', 'requires experience',
    'job opening', 'position available', 'immediate hiring',
    'apply now', 'join our team', 'responsibilities include'
]

NEGATIVE_KEYWORDS = [
    'high pressure', 'tight deadlines', 'overtime expected',
    'stressful environment', 'limited growth', 'contract position',
    'unpaid overtime', 'no work-life balance', 'high turnover'
]

# ================================
# Dashboard Configuration
# ================================
DASHBOARD_CONFIG = {
    'title': 'Real-Time Job Market Sentiment Analyzer',
    'refresh_interval': 10,  # Seconds between dashboard refreshes
    'page_icon': '📊',
    'layout': 'wide'
}

# ================================
# Analysis Thresholds
# ================================
ANALYSIS_CONFIG = {
    'sentiment_threshold': {
        'positive': 0.1,  # Score > 0.1 = Positive
        'negative': -0.1  # Score < -0.1 = Negative
    },
    'salary_change_threshold': {
        'increase': 0.05,  # > 5% increase
        'decrease': -0.05  # < -5% decrease
    }
}

# ================================
# Review Categories Logic
# ================================
REVIEW_CATEGORIES = {
    'excellent': {'sentiment': 'Positive', 'trend': 'Increasing'},
    'good': {'sentiment': 'Positive', 'trend': 'Stable'},
    'improving': {'sentiment': 'Neutral', 'trend': 'Increasing'},
    'average': {'sentiment': 'Neutral', 'trend': 'Stable'},
    'caution': {'sentiment': 'Positive', 'trend': 'Decreasing'},
    'risky': {'sentiment': 'Neutral', 'trend': 'Decreasing'},
    'avoid': {'sentiment': 'Negative', 'trend': 'Decreasing'}
}

print("✅ Configuration loaded successfully!")