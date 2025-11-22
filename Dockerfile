# Use Python 3.11 (stable with SQLAlchemy)
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy backend and requirements
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --default-timeout=200 --retries=50 -r requirements.txt

# Copy all project files
COPY . .

# Expose port (Render uses $PORT)
EXPOSE 10000

# Start FastAPI
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "10000"]
