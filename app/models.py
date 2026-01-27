from pydantic import BaseModel


class StartChallengePayload(BaseModel):
    target_distance_km: float


class RunUpdate(BaseModel):
    user_distance: float  # metros acumulados enviados pelo usuário
