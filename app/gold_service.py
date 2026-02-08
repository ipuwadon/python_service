from fastapi import APIRouter, Query
import requests
import os

router = APIRouter()

API_KEY = os.getenv("GOLD_API_KEY")
BASE_URL = "https://www.goldapi.io/api/XAU/USD"

@router.get("/get_price")
def get_gold_price(date: str = Query( ... , description="Date in YYYYMMDD format")):
    url = f"{BASE_URL}/{date}"
    headers = {"x-access-token": API_KEY, "Content-Type": "application/json"}

    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        return {
            "date": date,
            "price": data.get("price"),
            "currency": data.get("currency"),
            "timestamp": data.get("timestamp")
        }
    else:
        return {"error": f"API error {response.status_code}", "details": response.text} 
