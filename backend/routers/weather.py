import os,requests, json
from fastapi import APIRouter, HTTPException

from dotenv import load_dotenv

load_dotenv() 
router = APIRouter(prefix="/weather", tags=["Weather"])
from redis import Redis
import os
from urllib.parse import urlparse
url = os.getenv("REDIS_URL")  # rediss://default:password@host:6379

p = urlparse(url)

r = Redis(
    host=p.hostname,
    port=p.port,
    username=p.username,
    password=p.password,
    ssl=True,              # SSL is OK now because URL is not parsed
    ssl_cert_reqs=None,
    decode_responses=True
)
print("🌤️ WEATHER SERVICE REDIS URL:", os.getenv("REDIS_URL"))
print("🌤️ WEATHER USING SSL:", True)



@router.get("/{city}")
def get_weather(city: str):
    cache_key = f"weather:{city.lower()}"
    cached = r.get(cache_key)
    if cached:
        return json.loads(cached)

    api_key =  os.getenv("WEATHER_API_KEY")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Invalid city")

    data = response.json()
    r.setex(cache_key, 600, json.dumps(data))  # cache for 10 minutes
    return data
