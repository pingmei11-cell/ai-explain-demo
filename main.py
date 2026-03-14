import os
import traceback

from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, Response
from openai import OpenAI

app = FastAPI()

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>AI Explain Demo</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 0 20px;
        }}
        textarea {{
            width: 100%;
            height: 100px;
            font-size: 16px;
            padding: 10px;
        }}
        button {{
            margin-top: 12px;
            padding: 10px 18px;
            font-size: 16px;
            cursor: pointer;
        }}
        .result {{
            margin-top: 24px;
            padding: 16px;
            background: #f4f4f4;
            border-radius: 8px;
            white-space: pre-wrap;
        }}
    </style>
</head>
<body>
    <h1>Simple AI Explain Website</h1>
    <p>Type a sentence. The AI will explain it in simple language.</p>

    <form method="post" action="/explain">
        <textarea name="user_text" placeholder="Example: Photosynthesis converts light into chemical energy.">{user_text}</textarea><br>
        <button type="submit">Explain</button>
    </form>

    <div class="result"><strong>AI explanation:</strong>

{result}</div>
</body>
</html>
"""

@app.get("/favicon.ico")
def favicon():
    return Response(status_code=204)

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML_PAGE.format(user_text="", result="Your answer will appear here.")

@app.post("/explain", response_class=HTMLResponse)
def explain(user_text: str = Form(...)):
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        print("DEBUG api key found:", bool(api_key))
        if not api_key:
            raise ValueError("OPENAI_API_KEY is not set in the environment.")

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-4.1",
            input=f"Explain the following sentence in plain English for a beginner:\n\n{user_text}"
        )

        result = response.output_text or "No text returned."

    except Exception as e:
        traceback.print_exc()
        result = f"Error: {type(e).__name__}: {str(e)}"

    return HTML_PAGE.format(user_text=user_text, result=result)