import pytest


@pytest.mark.slow
def test_sum_of_squares():
    total = sum(i * i for i in range(1_000_000))

    assert total == 333332833333500000