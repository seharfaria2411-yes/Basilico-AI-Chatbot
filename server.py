import os, json, re, requests
from flask import Flask, request, jsonify, send_from_directory

KEY = os.environ["GEMINI_API_KEY"]
MODEL = "gemini-3.5-flash-lite"

def clean(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    return re.sub(r'\n{3,}', '\n\n', t).strip()

pages = []
for p in json.load(open("site.json", encoding="utf-8")):
    t = clean(p.get("text") or "")
    if len(t) < 50 or "One moment, please" in t or "Resource Limit" in t:
        continue
    pages.append(f"SOURCE: {p['url']}\n{t}")
CONTEXT = "\n\n=====\n\n".join(pages)

def ask(q):
    prompt = f"""You are a customer support assistant for Basilico by Sara restaurant in Lahore.
Answer ONLY from the website content below. If the answer is not there, say you don't know
and suggest contacting the restaurant. Reply in the same language as the question.
End with a line: Source: <url of the page you used>

WEBSITE CONTENT:
{CONTEXT}

QUESTION: {q}"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    r = requests.post(url, headers={"x-goog-api-key": KEY},
                      json={"contents": [{"parts": [{"text": prompt}]}]})
    d = r.json()
    try:
        return d["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return "Error: " + str(d)[:300]

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/ask", methods=["POST"])
def ask_route():
    q = (request.json or {}).get("question", "")
    return jsonify({"answer": ask(q)})

app.run(port=5000)
