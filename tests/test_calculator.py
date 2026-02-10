import pytest

from bugfix_demo.calculator import add_positive


def test_add_positive_sums_two_non_negative_integers() -> None:
    assert add_positive(2, 3) == 5


@pytest.mark.parametrize(
    "a,b",
    [
        (-1, 0),
        (0, -1),
        (-2, -3),
    ],
)
def test_add_positive_raises_value_error_with_negative_inputs(a: int, b: int) -> None:
    with pytest.raises(ValueError):
        add_positive(a, b)
