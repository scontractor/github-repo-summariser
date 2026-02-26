# AI Repository Summarizer API

A high-performance Python API that converts technical GitHub repository data into human-readable summaries. This project was developed as part of the AI Performance Engineering assignment.

## 🚀 Performance Engineering Features
* **Asynchronous Design:** Built with **FastAPI** to ensure non-blocking request handling and high concurrency.
* **Optimized LLM Selection:** Powered by **Gemini 3 Flash** via an OpenAI-compatible interface, providing a balance of high-quality reasoning and industry-leading speed (Low TTFT).
* **Metadata Extraction:** Implements intelligent fetching of repository descriptions and README content to provide context-aware summaries.

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Framework:** FastAPI (Web Server)
* **Server:** Uvicorn (ASGI)
* **Libraries:** * `PyGithub`: For interacting with the GitHub REST API.
    * `openai`: Used as a universal client to communicate with Gemini.
    * `python-dotenv`: For secure credential management.

## 📖 How It Works
1. **Request:** The user sends a GET request to `/summarize?repo_url=...`
2. **Data Retrieval:** The API uses a Personal Access Token to fetch the repository's description and README from GitHub.
3. **AI Processing:** The text is passed to the Gemini 3 Flash model with a custom system prompt to "humanize" the technical jargon.
4. **Response:** The API returns a JSON object containing the repo name, star count, and the generated summary.

## 🚦 Getting Started

### 1. Installation
Install the required dependencies using pip:
```bash
pip install fastapi uvicorn PyGithub openai python-dotenv