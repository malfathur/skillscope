"""
Curated skills taxonomy for keyword matching.
Each entry: (canonical_name, category, aliases[])
Add/edit here to improve extraction coverage.
"""

SKILLS: list[dict] = [
    # --- Programming Languages ---
    {"skill": "Python", "category": "Programming", "aliases": ["python"]},
    {"skill": "R", "category": "Programming", "aliases": [r"\bR\b"]},
    {"skill": "SQL", "category": "Programming", "aliases": ["sql"]},
    {"skill": "Java", "category": "Programming", "aliases": [r"\bjava\b"]},
    {"skill": "Scala", "category": "Programming", "aliases": ["scala"]},
    {"skill": "JavaScript", "category": "Programming", "aliases": ["javascript", r"\bjs\b"]},
    {"skill": "TypeScript", "category": "Programming", "aliases": ["typescript"]},
    {"skill": "C#", "category": "Programming", "aliases": [r"c#", "c sharp"]},
    {"skill": ".NET", "category": "Programming", "aliases": [r"\.net\b", r"\bdotnet\b"]},
    {"skill": "VBA", "category": "Programming", "aliases": [r"\bvba\b"]},
    {"skill": "Rust", "category": "Programming", "aliases": [r"\brust\b"]},
    {"skill": "C++", "category": "Programming", "aliases": [r"c\+\+"]},
    {"skill": "Go", "category": "Programming", "aliases": [r"\bgo\b", "golang"]},
    {"skill": "Bash", "category": "Programming", "aliases": ["bash", "shell scripting"]},
    {"skill": "PHP", "category": "Programming", "aliases": [r"\bphp\b"]},
    {"skill": "MATLAB", "category": "Programming", "aliases": [r"\bmatlab\b"]},

    # --- Web Frameworks ---
    {"skill": "FastAPI", "category": "Web Framework", "aliases": ["fastapi"]},
    {"skill": "Flask", "category": "Web Framework", "aliases": [r"\bflask\b"]},
    {"skill": "Django", "category": "Web Framework", "aliases": ["django"]},
    {"skill": "Node.js", "category": "Web Framework", "aliases": ["node.js", "nodejs", r"\bnode\b"]},
    {"skill": "React", "category": "Web Framework", "aliases": [r"\breact\b", "react.js", "reactjs"]},
    {"skill": "Angular", "category": "Web Framework", "aliases": ["angular"]},
    {"skill": "REST API", "category": "Web Framework", "aliases": ["rest api", "restful"]},
    {"skill": "GraphQL", "category": "Web Framework", "aliases": ["graphql"]},
    {"skill": "Webhook", "category": "Web Framework", "aliases": ["webhook"]},
    {"skill": "SOAP", "category": "Web Framework", "aliases": [r"\bsoap\b"]},
    {"skill": "gRPC", "category": "Web Framework", "aliases": ["grpc"]},

    # --- ML / AI Frameworks ---
    {"skill": "TensorFlow", "category": "ML Framework", "aliases": ["tensorflow"]},
    {"skill": "PyTorch", "category": "ML Framework", "aliases": ["pytorch"]},
    {"skill": "scikit-learn", "category": "ML Framework", "aliases": ["scikit.learn", "sklearn"]},
    {"skill": "Keras", "category": "ML Framework", "aliases": ["keras"]},
    {"skill": "Hugging Face", "category": "ML Framework", "aliases": ["hugging face", "huggingface", "transformers"]},
    {"skill": "LangChain", "category": "ML Framework", "aliases": ["langchain"]},
    {"skill": "LlamaIndex", "category": "ML Framework", "aliases": ["llamaindex", "llama.?index"]},
    {"skill": "OpenAI API", "category": "ML Framework", "aliases": ["openai", "gpt.?4", "gpt.?3", "chatgpt"]},
    {"skill": "Gemini", "category": "ML Framework", "aliases": [r"\bgemini\b"]},
    {"skill": "Claude API", "category": "ML Framework", "aliases": [r"claude api", "anthropic"]},
    {"skill": "LLaMA", "category": "ML Framework", "aliases": [r"\bllama\b"]},
    {"skill": "Mistral", "category": "ML Framework", "aliases": [r"\bmistral\b"]},
    {"skill": "Chatbot", "category": "ML Framework", "aliases": ["chatbot", "chat bot"]},
    {"skill": "XGBoost", "category": "ML Framework", "aliases": ["xgboost"]},
    {"skill": "LightGBM", "category": "ML Framework", "aliases": ["lightgbm"]},

    # --- LLM / GenAI ---
    {"skill": "LLM", "category": "GenAI", "aliases": [r"\bllm\b", r"\bllms\b", "large language model"]},
    {"skill": "RAG", "category": "GenAI", "aliases": [r"\brag\b", "retrieval.augmented"]},
    {"skill": "AI Agent", "category": "GenAI", "aliases": ["agentic", "ai agent", "multi.?agent", "autonomous agent"]},
    {"skill": "Prompt Engineering", "category": "GenAI", "aliases": ["prompt engineer"]},
    {"skill": "Fine-tuning", "category": "GenAI", "aliases": ["fine.?tun", "finetuning"]},
    {"skill": "Vector Database", "category": "GenAI", "aliases": ["vector db", "vector database", "pinecone", "weaviate", "chroma", "qdrant", "faiss"]},
    {"skill": "Embeddings", "category": "GenAI", "aliases": ["embedding"]},
    {"skill": "CrewAI", "category": "GenAI", "aliases": ["crewai"]},
    {"skill": "AutoGen", "category": "GenAI", "aliases": ["autogen"]},

    # --- Automation Tools ---
    {"skill": "n8n", "category": "Automation", "aliases": [r"\bn8n\b"]},
    {"skill": "Zapier", "category": "Automation", "aliases": ["zapier"]},
    {"skill": "Power Automate", "category": "Automation", "aliases": ["power automate", "ms automate"]},
    {"skill": "Make.com", "category": "Automation", "aliases": ["make.com", r"make automation"]},

    # --- Data Engineering ---
    {"skill": "Apache Spark", "category": "Data Engineering", "aliases": [r"\bspark\b", "pyspark"]},
    {"skill": "Apache Kafka", "category": "Data Engineering", "aliases": ["kafka"]},
    {"skill": "Airflow", "category": "Data Engineering", "aliases": ["airflow"]},
    {"skill": "dbt", "category": "Data Engineering", "aliases": [r"\bdbt\b"]},
    {"skill": "Databricks", "category": "Data Engineering", "aliases": ["databricks"]},
    {"skill": "ETL", "category": "Data Engineering", "aliases": [r"\betl\b", "extract.transform.load"]},
    {"skill": "Data Pipeline", "category": "Data Engineering", "aliases": ["data pipeline", "data ingestion"]},
    {"skill": "pandas", "category": "Data Engineering", "aliases": [r"\bpandas\b"]},
    {"skill": "NumPy", "category": "Data Engineering", "aliases": [r"\bnumpy\b"]},

    # --- Databases ---
    {"skill": "PostgreSQL", "category": "Database", "aliases": ["postgres", "postgresql"]},
    {"skill": "MySQL", "category": "Database", "aliases": ["mysql"]},
    {"skill": "SQL Server", "category": "Database", "aliases": ["sql server", "mssql"]},
    {"skill": "Oracle DB", "category": "Database", "aliases": [r"\boracle\b"]},
    {"skill": "MongoDB", "category": "Database", "aliases": ["mongodb", "mongo"]},
    {"skill": "BigQuery", "category": "Database", "aliases": ["bigquery"]},
    {"skill": "Snowflake", "category": "Database", "aliases": ["snowflake"]},
    {"skill": "Redshift", "category": "Database", "aliases": ["redshift"]},
    {"skill": "Elasticsearch", "category": "Database", "aliases": ["elasticsearch"]},
    {"skill": "DynamoDB", "category": "Database", "aliases": ["dynamodb"]},

    # --- Cloud ---
    {"skill": "AWS", "category": "Cloud", "aliases": [r"\baws\b", "amazon web services"]},
    {"skill": "GCP", "category": "Cloud", "aliases": [r"\bgcp\b", "google cloud"]},
    {"skill": "Azure", "category": "Cloud", "aliases": ["azure"]},
    {"skill": "AWS SageMaker", "category": "Cloud", "aliases": ["sagemaker"]},
    {"skill": "AWS Lambda", "category": "Cloud", "aliases": [r"\blambda\b"]},
    {"skill": "AWS S3", "category": "Cloud", "aliases": [r"\bs3\b", "aws s3"]},

    # --- MLOps / DevOps ---
    {"skill": "Docker", "category": "MLOps", "aliases": ["docker"]},
    {"skill": "Kubernetes", "category": "MLOps", "aliases": ["kubernetes", "k8s"]},
    {"skill": "MLflow", "category": "MLOps", "aliases": ["mlflow"]},
    {"skill": "CI/CD", "category": "MLOps", "aliases": ["ci.?cd"]},
    {"skill": "Jenkins", "category": "MLOps", "aliases": ["jenkins"]},
    {"skill": "GitHub Actions", "category": "MLOps", "aliases": ["github actions"]},
    {"skill": "GitLab CI", "category": "MLOps", "aliases": ["gitlab ci", "gitlab.ci"]},
    {"skill": "Git", "category": "MLOps", "aliases": [r"\bgit\b", "github", "gitlab"]},
    {"skill": "Terraform", "category": "MLOps", "aliases": ["terraform"]},
    {"skill": "Ansible", "category": "MLOps", "aliases": ["ansible"]},

    # --- Monitoring ---
    {"skill": "Grafana", "category": "Monitoring", "aliases": ["grafana"]},
    {"skill": "Prometheus", "category": "Monitoring", "aliases": ["prometheus"]},
    {"skill": "Datadog", "category": "Monitoring", "aliases": ["datadog"]},

    # --- Infrastructure ---
    {"skill": "Redis", "category": "Infrastructure", "aliases": [r"\bredis\b"]},
    {"skill": "RabbitMQ", "category": "Infrastructure", "aliases": ["rabbitmq"]},

    # --- Productivity / Office ---
    {"skill": "Excel", "category": "Productivity", "aliases": [r"\bexcel\b", "microsoft excel"]},
    {"skill": "Google Sheets", "category": "Productivity", "aliases": ["google sheets"]},
    {"skill": "PowerPoint", "category": "Productivity", "aliases": ["powerpoint", "power point"]},
    {"skill": "Jira", "category": "Productivity", "aliases": [r"\bjira\b"]},
    {"skill": "Confluence", "category": "Productivity", "aliases": ["confluence"]},

    # --- Data Visualization ---
    {"skill": "Tableau", "category": "Visualization", "aliases": ["tableau"]},
    {"skill": "Power BI", "category": "Visualization", "aliases": ["power bi", "powerbi"]},
    {"skill": "Matplotlib", "category": "Visualization", "aliases": ["matplotlib"]},
    {"skill": "Seaborn", "category": "Visualization", "aliases": ["seaborn"]},
    {"skill": "Plotly", "category": "Visualization", "aliases": ["plotly"]},
    {"skill": "Looker", "category": "Visualization", "aliases": ["looker"]},
    {"skill": "Qlik", "category": "Visualization", "aliases": [r"\bqlik\b"]},

    # --- Analytics / Statistics ---
    {"skill": "Statistics", "category": "Analytics", "aliases": ["statistic", "statistical"]},
    {"skill": "A/B Testing", "category": "Analytics", "aliases": ["a/b test", "a.b testing", "hypothesis test"]},
    {"skill": "Regression", "category": "Analytics", "aliases": ["regression"]},
    {"skill": "Classification", "category": "Analytics", "aliases": ["classification"]},
    {"skill": "Clustering", "category": "Analytics", "aliases": ["clustering"]},
    {"skill": "NLP", "category": "Analytics", "aliases": [r"\bnlp\b", "natural language processing"]},
    {"skill": "Computer Vision", "category": "Analytics", "aliases": ["computer vision", "image recognition"]},
    {"skill": "Time Series", "category": "Analytics", "aliases": ["time series", "forecasting"]},
    {"skill": "OpenCV", "category": "Analytics", "aliases": ["opencv"]},
    {"skill": "YOLO", "category": "Analytics", "aliases": [r"\byolo\b"]},

    # --- Process / Soft Skills ---
    {"skill": "Agile", "category": "Process", "aliases": ["agile", "scrum", "sprint"]},
    {"skill": "Communication", "category": "Process", "aliases": ["communicat"]},
    {"skill": "Stakeholder Management", "category": "Process", "aliases": ["stakeholder"]},
]
