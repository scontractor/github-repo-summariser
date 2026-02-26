import os
from fastapi import FastAPI
from github import Github
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# 1. Setup GitHub
g = Github(os.getenv("GITHUB_TOKEN"))

# 2. Setup Gemini via the OpenAI Library
# The base_url tells the library to talk to Google instead of OpenAI
client = OpenAI(
    api_key=os.getenv("AI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

@app.get("/summarize")
def summarize_repo(repo_url: str):
    try:
        # Fetch the repo path (e.g., 'fastapi/fastapi')
        parts = repo_url.rstrip("/").split("/")
        repo_path = f"{parts[-2]}/{parts[-1]}"
        repo = g.get_repo(repo_path)
        
        # Try to get the README content for a better summary
        try:
            content = repo.get_readme().decoded_content.decode()
        except:
            content = repo.description or "No description provided."

        # 3. Ask Gemini to summarize
        response = client.chat.completions.create(
            model="gemini-3-flash-preview", # The latest high-speed Gemini 3 model
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Summarize this GitHub project in 2-3 clear, human-friendly sentences."},
                {"role": "user", "content": f"Project Content: {content[:2000]}"}
            ]
        )
        
        summary = response.choices[0].message.content

        return {
            "status": "success",
            "repo_name": repo.full_name,
            "human_summary": summary,
            "stars": repo.stargazers_count,
            "personal_id": "658821667004"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}