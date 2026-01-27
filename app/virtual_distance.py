def calculate_virtual_distance(pace: float, elapsed_time: float) -> float:
    """
    pace em m/s
    tempo em segundos
    """
    return pace * elapsed_time


def has_reached_target(user_distance: float, target_distance: float) -> bool:
    return user_distance >= target_distance
