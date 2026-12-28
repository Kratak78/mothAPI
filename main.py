import json
import random
from pathlib import Path
from fastapi import FastAPI

app = FastAPI()

DIR = Path(__file__).resolve().parent
FACTS_FILE = DIR / "facts.json"

def get_fact(force_rare: bool = False):
    if force_rare or random.randint(1, 100) == 1:
        return {"message": "An exceptionally rare Frosted Phoenix moth (Titanomis sisyrota) has appeared in your response (1 in 100 chance).", "rare": True}
    
    with open(FACTS_FILE, "r", encoding="utf-8") as file:
        facts = json.load(file)

    return {"message": random.choice(facts), "rare": False}


@app.get("/")
def api_fact():
    return get_fact()

@app.get("/rare")
def rare_fact():
    return get_fact(True)