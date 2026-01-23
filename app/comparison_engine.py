def calculate_delta(
    user_distance: float,
    virtual_distance: float
) -> float:
    """
    Retorna diferença em metros:
    positivo = usuário na frente
    negativo = atrás
    """
    return user_distance - virtual_distance
