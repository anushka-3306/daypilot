import os, requests, json
from fastapi import APIRouter
import redis
from dotenv import load_dotenv

load_dotenv() 
router = APIRouter(prefix="/news", tags=["News"])
r = redis.Redis(host='localhost', port=6379, db=1)

@router.get("/")
def get_news():
    cache_key = "news:tech"
    cached = r.get(cache_key)
    if cached:
        return json.loads(cached)

    api_key =  os.getenv("NEWS_API_KEY")
    url = f"https://newsapi.org/v2/top-headlines?category=technology&apiKey={api_key}"
    response = requests.get(url)
    articles = response.json().get("articles", [])[:6]
    if not articles:
        return {"error": "No articles found"}
    r.setex(cache_key, 1800, json.dumps(articles))  # cache for 30 mins
    
    return articles
