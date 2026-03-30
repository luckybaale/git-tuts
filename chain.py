import os
from candidate_match_agent import build_candidate_match_chain
gemini_api_key = os.environ["GEMINI_API_KEY"]
match_agent = build_candidate_match_chain(gemini_api_key)
job_desc = """
Senior Python Backend Engineer
- 5+ years experience
- FastAPI, SQLAlchemy, PostgreSQL
- Experience with async IO and distributed systems
"""
candidate = """
Name: Jane Doe
Experience: 6 years backend
Tech: Python, FastAPI, Django, SQLAlchemy, PostgreSQL, Redis, Docker, Kubernetes
Worked on large-scale microservices and async APIs.
"""
result = match_agent(job_desc, candidate)
print("Score:", result["score"])
print("Explanation:", result["explanation"])

