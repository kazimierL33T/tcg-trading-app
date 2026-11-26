# ========================================================================
# Dockerfile - recipe for building the API backend container image
# Docker runs these from top to bottom when building the image.
# ========================================================================

# Small official Python image
FROM python:3.12-slim

# All following commands run inside /app
WORKDIR /app

# Copy requirements.txt first so Docker caches the install layer;
# it only re-runs when requirements.txt changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the code
COPY . .

# Default start command (compose overrides it with --reload for dev)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]


