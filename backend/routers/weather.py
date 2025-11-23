import os,requests, json
from fastapi import APIRouter, HTTPException
import redis
from dotenv import load_dotenv

load_dotenv() 
router = APIRouter(prefix="/weather", tags=["Weather"])

# Redis setup (assuming Redis is running locally)
r = redis.Redis.from_url(
    os.getenv("REDIS_URL"),
    decode_responses=True,
    ssl=True,
    ssl_cert_reqs=None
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
