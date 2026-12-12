import asyncio, json
from langchain_olostep import crawl_website

result = asyncio.run(crawl_website.ainvoke({
    "start_url": "https://basilicobysara.com/",
    "max_pages": 15,
}))

with open("site.json", "w", encoding="utf-8") as f:
    json.dump(result, f)

print(str(result)[:500])
