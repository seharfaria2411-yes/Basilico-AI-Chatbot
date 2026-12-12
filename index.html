import os, json, time, requests

KEY = os.environ["OLOSTEP_API_KEY"]
H = {"Authorization": f"Bearer {KEY}"}
BASE = "https://api.olostep.com/v1"
CRAWL_ID = "crawl_9j8q6nfak8"
for _ in range(30):
    info = requests.get(f"{BASE}/crawls/{CRAWL_ID}", headers=H).json()
    print("status:", info.get("status"))
    if info.get("status") == "completed":
        break
    time.sleep(10)
data = requests.get(f"{BASE}/crawls/{CRAWL_ID}/pages", headers=H).json()
pages = data.get("pages", [])
print("pages mile:", len(pages))

out = []
for p in pages:
    r = requests.get(f"{BASE}/retrieve", headers=H,
        params={"retrieve_id": p["retrieve_id"], "formats": "markdown"}).json()
    out.append({"url": p["url"], "text": r.get("markdown_content")})

with open("site.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False)
print("saved", len(out), "pages")
