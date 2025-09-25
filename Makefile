main: format
		uv run main.py

format:
		# uvx ruff check --select I --fix .
		uv run ruff check --fix .
		uv format

celery: docker-start
		celery -A tasks worker --beat -l INFO

docker-start:
		docker compose up -d
