import pytest
from controllers import operation

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (5, -4, 1),
        (7, 8, 15),
        (None, 2, None),
        (1, None, None),
    ],
)
def test_operation(a, b, expected) -> None:
    assert operation(a, b) == expected