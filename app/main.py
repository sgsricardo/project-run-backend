from fastapi import FastAPI
from pydantic import BaseModel
from app.virtual_distance import has_reached_virtual_distance
from app.comparison_engine import calculate_delta
app = FastAPI()

# =====================
# Health check
# =====================
@app.get("/health")
def health_check():
    return {"status": "ok"}


# =====================
# Models
# =====================
class ChallengeUpdate(BaseModel):
    user_id: str
    challenge_id: str
    current_distance: float
    elapsed_time: float
    pace: float


# =====================
# Endpoints
# =====================

@app.post("/challenge/update")
def update_challenge(data: ChallengeUpdate):
    virtual_distance = data.pace * data.elapsed_time

    delta = calculate_delta(
        user_distance=data.current_distance,
        virtual_distance=virtual_distance
    )

    if has_reached_virtual_distance(
        user_distance=data.current_distance,
        virtual_distance=virtual_distance
    ):
        status = "won"
    else:
        status = "running"

    return {
        "status": status,
        "user_distance": data.current_distance,
        "virtual_distance": round(virtual_distance, 2),
        "delta_meters": round(delta, 2)
    }

