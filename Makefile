.PHONY: test cov clean

test:
	pytest

cov:
	pytest --cov --cov-report=term-missing

clean:
	rm -rf .pytest_cache .coverage htmlcov