from flask import Flask, render_template, request
import openai
import os

app = Flask(__name__)

# Load your API key from environment variables on Render
openai.api_key = os.environ.get("OPENAI_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    summary = ""
    if request.method == "POST":
        text = request.form.get("text")
        if text:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a legal document summarizer."},
                    {"role": "user", "content": f"Summarize this for a busy lawyer:\n\n{text}"}
                ],
                max_tokens=300
            )
            summary = response["choices"][0]["message"]["content"]
    return render_template("index.html", summary=summary)
