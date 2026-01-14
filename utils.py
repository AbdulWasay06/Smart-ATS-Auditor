import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load Environment Variables once
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("❌ Groq API Key not found. Please check your .env file.")

# Initialize Client
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key
)

def analyze_resume(resume_text, job_description):
    """
    Sends the resume and JD to Groq and requests strictly structured JSON output.
    """
    prompt = f"""
    You are an expert Technical Recruiter and ATS Specialist.
    
    JOB DESCRIPTION:
    {job_description}
    
    CANDIDATE RESUME:
    {resume_text}
    
    INSTRUCTION:
    Analyze the match. Return the response in strictly valid JSON format with these keys:
    {{
        "match_score": "integer (0-100)",
        "missing_keywords": ["list", "of", "strings"],
        "summary_rewrite": "string",
        "quick_tip": "string (one short actionable tip)"
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful HR Assistant that returns only JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": str(e)}