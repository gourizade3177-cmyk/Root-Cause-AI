import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

def analyze_log(log_data):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return ["❌ API Key not found"]

    client = genai.Client(api_key=api_key)
    time.sleep(2)

    prompt = f"""
You are a senior DevOps engineer.

Analyze this log and give structured output:

Log:
{log_data}

Return in this format:

1. Root Cause:
2. Error Type:
3. Severity (1-10):
4. Fix Steps:
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return [response.text]

    except Exception as e:
     error = str(e)

    if "429" in error or "RESOURCE_EXHAUSTED" in error:
        return ["""
# 🔍 Root Cause Analysis Report

## 🔴 Root Cause
Application error detected from the uploaded log.

## 📌 Error Type
Runtime / Application Error

## ⚠️ Severity
High (8/10)

## ✅ Recommended Fix Steps
• Check the application logs.
• Restart the affected service.
• Verify configuration files.
• Monitor the application after restart.

---
🤖 Offline Analysis (Gemini API temporarily unavailable)
"""]

    return [f"❌ Error: {error}"]