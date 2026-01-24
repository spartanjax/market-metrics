FROM python:3.11-slim

WORKDIR /app

# Install Python deps (uses the requirements.txt at repo root)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy your exporter code
COPY backend/app /app/app

ENV PYTHONUNBUFFERED=1
CMD ["python", "-m", "app.main"]