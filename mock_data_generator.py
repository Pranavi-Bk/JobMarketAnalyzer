"""
Mock Data Generator for Job Market Sentiment Analyzer
Generates realistic job postings with varying sentiment, salaries, and skills
"""

import random
import json
from datetime import datetime
from config import (
    COMPANIES, JOB_ROLES, LOCATIONS, SKILLS_POOL, 
    SALARY_RANGES, POSITIVE_KEYWORDS, NEUTRAL_KEYWORDS, 
    NEGATIVE_KEYWORDS
)

class JobPostingGenerator:
    """Generates realistic job postings"""
    
    def __init__(self):
        self.job_counter = 0
    
    def generate_job_description(self, role, sentiment_type='neutral'):
        """Generate job description with specific sentiment"""
        
        base_descriptions = {
            'Data Analyst': [
                "analyze business data and provide insights",
                "work with SQL databases and create reports",
                "collaborate with stakeholders on data-driven decisions"
            ],
            'Data Scientist': [
                "build machine learning models",
                "analyze complex datasets",
                "develop predictive analytics solutions"
            ],
            'Machine Learning Engineer': [
                "develop and deploy ML models",
                "work on deep learning projects",
                "optimize model performance"
            ],
            'Software Engineer': [
                "design and develop software applications",
                "write clean and maintainable code",
                "participate in code reviews"
            ],
            'Java Developer': [
                "develop Java-based applications",
                "work on backend services",
                "implement REST APIs"
            ],
            'Python Developer': [
                "develop Python applications",
                "work on automation scripts",
                "build scalable backend systems"
            ],
            'Frontend Developer': [
                "build responsive user interfaces",
                "work with modern JavaScript frameworks",
                "ensure cross-browser compatibility"
            ],
            'Backend Developer': [
                "develop server-side logic",
                "design database schemas",
                "build RESTful APIs"
            ],
            'Full Stack Developer': [
                "work on both frontend and backend",
                "develop end-to-end features",
                "integrate APIs and databases"
            ],
            'DevOps Engineer': [
                "manage CI/CD pipelines",
                "work with cloud infrastructure",
                "automate deployment processes"
            ],
            'Cloud Engineer': [
                "design cloud architecture",
                "manage AWS/Azure/GCP resources",
                "optimize cloud costs"
            ],
            'Database Administrator': [
                "manage database systems",
                "ensure data security and backup",
                "optimize database performance"
            ],
            'Business Analyst': [
                "gather business requirements",
                "create documentation and specifications",
                "bridge gap between business and tech teams"
            ],
            'Product Manager': [
                "define product strategy and roadmap",
                "work with cross-functional teams",
                "prioritize features and requirements"
            ],
            'QA Engineer': [
                "develop test plans and test cases",
                "perform manual and automated testing",
                "identify and report bugs"
            ]
        }
        
        # Get base description for the role
        role_descriptions = base_descriptions.get(role, ["perform job responsibilities"])
        description_parts = random.sample(role_descriptions, min(2, len(role_descriptions)))
        
        # Add sentiment-based keywords
        if sentiment_type == 'positive':
            keywords = random.sample(POSITIVE_KEYWORDS, random.randint(2, 3))
        elif sentiment_type == 'negative':
            keywords = random.sample(NEGATIVE_KEYWORDS, random.randint(1, 2))
        else:
            keywords = random.sample(NEUTRAL_KEYWORDS, random.randint(1, 2))
        
        # Combine into description
        description = f"We are {keywords[0]}. You will {description_parts[0]}"
        if len(description_parts) > 1:
            description += f" and {description_parts[1]}"
        description += f". {keywords[-1]}."
        
        return description
    
    def generate_skills(self, role):
        """Generate relevant skills for the role"""
        role_skill_mapping = {
            'Data Analyst': ['Python', 'SQL', 'Excel', 'Tableau', 'Power BI'],
            'Data Scientist': ['Python', 'Machine Learning', 'TensorFlow', 'SQL', 'Pandas'],
            'Machine Learning Engineer': ['Python', 'TensorFlow', 'PyTorch', 'Deep Learning', 'AWS'],
            'Software Engineer': ['Python', 'Java', 'Git', 'REST API', 'SQL'],
            'Java Developer': ['Java', 'Spring', 'SQL', 'Git', 'REST API'],
            'Python Developer': ['Python', 'Django', 'SQL', 'Git', 'REST API'],
            'Frontend Developer': ['JavaScript', 'React', 'HTML', 'CSS', 'Git'],
            'Backend Developer': ['Python', 'Node.js', 'SQL', 'REST API', 'Git'],
            'Full Stack Developer': ['JavaScript', 'React', 'Node.js', 'SQL', 'Git'],
            'DevOps Engineer': ['Docker', 'Kubernetes', 'AWS', 'Jenkins', 'CI/CD'],
            'Cloud Engineer': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes'],
            'Database Administrator': ['SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis'],
            'Business Analyst': ['SQL', 'Excel', 'Tableau', 'Agile', 'Scrum'],
            'Product Manager': ['Agile', 'Scrum', 'SQL', 'Excel', 'Tableau'],
            'QA Engineer': ['Selenium', 'Python', 'Java', 'Jenkins', 'Git']
        }
        
        base_skills = role_skill_mapping.get(role, ['Python', 'SQL', 'Git'])
        # Add 3-5 skills for this job
        num_skills = random.randint(3, 5)
        selected_skills = random.sample(base_skills, min(num_skills, len(base_skills)))
        
        # Sometimes add random skills from the pool
        if random.random() > 0.5:
            extra_skills = random.sample(SKILLS_POOL, random.randint(1, 2))
            selected_skills.extend(extra_skills)
        
        return list(set(selected_skills))  # Remove duplicates
    
    def generate_salary(self, role, company):
        """Generate salary based on role and company tier"""
        
        # Company tiers (affects salary)
        tier_1 = ['Google', 'Amazon', 'Microsoft', 'Meta', 'Apple']
        tier_2 = ['Flipkart', 'Swiggy', 'Zomato', 'Paytm', 'PhonePe', 'Accenture', 'IBM', 'Oracle']
        tier_3 = ['TCS', 'Infosys', 'Wipro', 'HCL', 'Tech Mahindra', 'Cognizant', 'Capgemini']
        
        base_min, base_max = SALARY_RANGES.get(role, (5, 15))
        
        # Adjust based on company tier
        if company in tier_1:
            salary_min = base_min * 1.5
            salary_max = base_max * 1.5
        elif company in tier_2:
            salary_min = base_min * 1.2
            salary_max = base_max * 1.2
        else:  # tier_3
            salary_min = base_min
            salary_max = base_max
        
        # Generate salary with some randomness
        salary = round(random.uniform(salary_min, salary_max), 1)
        
        # Add some variation to create trends (±10%)
        variation = random.uniform(-0.1, 0.1)
        salary = round(salary * (1 + variation), 1)
        
        return salary
    
    def generate_sentiment_type(self):
        """Randomly decide sentiment type with weighted probability"""
        sentiment_weights = [
            ('positive', 0.6),   # 60% positive
            ('neutral', 0.3),    # 30% neutral
            ('negative', 0.1)    # 10% negative
        ]
        
        sentiments = [s[0] for s in sentiment_weights]
        weights = [s[1] for s in sentiment_weights]
        
        return random.choices(sentiments, weights=weights)[0]
    
    def generate_job_posting(self):
        """Generate a complete job posting"""
        self.job_counter += 1
        
        company = random.choice(COMPANIES)
        role = random.choice(JOB_ROLES)
        location = random.choice(LOCATIONS)
        sentiment_type = self.generate_sentiment_type()
        
        job_posting = {
            'job_id': f'JOB_{self.job_counter:06d}',
            'company': company,
            'role': role,
            'location': location,
            'salary': self.generate_salary(role, company),
            'job_description': self.generate_job_description(role, sentiment_type),
            'skills': self.generate_skills(role),
            'posted_date': datetime.now().isoformat(),
            'source': 'mock_generator',
            'sentiment_hint': sentiment_type  # For validation (won't be sent to Kafka)
        }
        
        return job_posting
    
    def generate_batch(self, batch_size=5):
        """Generate a batch of job postings"""
        return [self.generate_job_posting() for _ in range(batch_size)]


def test_generator():
    """Test the job posting generator"""
    print("="*70)
    print("🧪 Testing Mock Data Generator")
    print("="*70)
    
    generator = JobPostingGenerator()
    
    # Generate 5 sample job postings
    print("\n📋 Generating 5 sample job postings:\n")
    
    for i in range(5):
        job = generator.generate_job_posting()
        
        print(f"\n{'='*70}")
        print(f"Job #{i+1}: {job['job_id']}")
        print(f"{'='*70}")
        print(f"Company:     {job['company']}")
        print(f"Role:        {job['role']}")
        print(f"Location:    {job['location']}")
        print(f"Salary:      {job['salary']} LPA")
        print(f"Skills:      {', '.join(job['skills'])}")
        print(f"Description: {job['job_description']}")
        print(f"Sentiment:   {job['sentiment_hint']}")
        print(f"Posted:      {job['posted_date']}")
    
    print("\n" + "="*70)
    print("✅ Mock data generator is working correctly!")
    print("="*70)
    
    # Show JSON format
    print("\n📄 Sample JSON format for Kafka:")
    sample_job = generator.generate_job_posting()
    # Remove sentiment_hint before showing (it won't be sent to Kafka)
    del sample_job['sentiment_hint']
    print(json.dumps(sample_job, indent=2))


if __name__ == "__main__":
    test_generator()