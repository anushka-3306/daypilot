import os, requests, json
from fastapi import APIRouter
import redis
from dotenv import load_dotenv

load_dotenv() 
router = APIRouter(prefix="/news", tags=["News"])
r = redis.Redis.from_url(
    os.getenv("REDIS_URL"),
    decode_responses=True,
    ssl=True,
    ssl_cert_reqs=None
)




@router.get("/{category}")
def get_news(category:str):
    

    api_key =  os.getenv("NEWS_API_KEY")
    url = f"https://newsapi.org/v2/top-headlines?category={category}&apiKey={api_key}"
    response = requests.get(url)
    articles = response.json().get("articles", [])[:10]
    if not articles:
        return {"error": "No articles found"}
    
    
    return articles
