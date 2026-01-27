# app/challenge_state.py

# armazenamento em memória (MVP)
_challenges = {}


def _make_key(user_id: str, challenge_id: str) -> str:
    return f"{user_id}:{challenge_id}"


def start_challenge(user_id: str, challenge_id: str, target_distance_km: float):
    key = _make_key(user_id, challenge_id)

    state = {
        "user_id": user_id,
        "challenge_id": challenge_id,
        "target_distance_km": target_distance_km,
        "total_virtual_distance": 0.0,   # metros
        "last_status": "running"
    }

    _challenges[key] = state
    return state


def get_state(user_id: str, challenge_id: str):
    key = _make_key(user_id, challenge_id)
    return _challenges.get(key)


def set_state(user_id: str, challenge_id: str, state: dict):
    key = _make_key(user_id, challenge_id)
    _challenges[key] = state

