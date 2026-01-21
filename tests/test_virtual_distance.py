from app.virtual_distance import has_reached_virtual_distance


def test_virtual_distance_reached():
    assert has_reached_virtual_distance(100, 50) is True


def test_virtual_distance_not_reached():
    assert has_reached_virtual_distance(30, 50) is False



