import time

# estado em memória (MVP)
challenge_state = None


def start_challenge_state(target_distance_km: float):
    global challenge_state

    challenge_state = {
        "target_distance_m": target_distance_km * 1000,
        "user_distance": 0.0,
        "virtual_distance": 0.0,
        "time_behind": 0.0,
        "status": "running",
        "last_update": time.time()
    }

    return challenge_state


def get_challenge_state():
    return challenge_state


def process_run(user_distance: float):
    """
    user_distance: metros acumulados do usuário
    """
    global challenge_state

    if challenge_state is None:
        return None

    now = time.time()
    delta_time = now - challenge_state["last_update"]
    challenge_state["last_update"] = now

    # velocidade do adversário virtual (m/s)
    VIRTUAL_SPEED = 3.2  # ~5:12 min/km

    # atualiza distâncias
    challenge_state["user_distance"] = user_distance
    challenge_state["virtual_distance"] += VIRTUAL_SPEED * delta_time

    # diferença
    diff = challenge_state["virtual_distance"] - challenge_state["user_distance"]

    # controle de tempo atrás
    if diff > 0:
        challenge_state["time_behind"] += delta_time
    else:
        challenge_state["time_behind"] = 0

    # condições de fim
    if challenge_state["user_distance"] >= challenge_state["target_distance_m"]:
        challenge_state["status"] = "won"

    elif challenge_state["time_behind"] > 20:  # 20s atrás
        challenge_state["status"] = "lost"

    return challenge_state
