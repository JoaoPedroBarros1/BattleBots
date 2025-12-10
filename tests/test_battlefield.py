from Final_Project.handlers.battlefield import Battlefield


def test_height_without_width():
    temp_map = Battlefield(8)
    assert temp_map.height == 8 and temp_map.width == 8


def test_height_and_width():
    temp_map = Battlefield(5, 10)
    assert temp_map.height == 5 and temp_map.width == 10


def test_height_zero():
    try:
        temp_map = Battlefield(0, 10)
        assert False
    except ValueError:
        assert True


def test_width_zero():
    try:
        temp_map = Battlefield(5, 0)
        assert False
    except ValueError:
        assert True
