FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir uv

COPY pyproject.toml .
RUN uv pip install --system --no-cache -e .

# Install Playwright browsers
RUN playwright install --with-deps chromium

COPY . .

CMD ["python", "-m", "app.main"]
