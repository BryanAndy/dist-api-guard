from fastapi import FastAPI, HTTPException
import time
import random

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, "name": "Test User"}

@app.get("/slow")
def slow():
    time.sleep(random.uniform(0.5, 1.5))
    return {"status": "slow"}