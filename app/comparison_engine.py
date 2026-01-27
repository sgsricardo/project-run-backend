def calculate_delta(user_distance: float, virtual_distance: float) -> float:
    """
    positivo = usuário na frente
    negativo = atrás
    """
    return user_distance - virtual_distance


def calculate_race_status(delta: float, margin: float = 5.0) -> str:
    if delta > margin:
        return "winning"
    elif delta < -margin:
        return "losing"
    return "running"
