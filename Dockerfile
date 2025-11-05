# 📁 Dockerfile (at project root)
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Create working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

# Add Alembic to requirements.txt
RUN pip install alembic

# Copy Alembic files
COPY alembic.ini .
# COPY alembic/versions alembic/versions/

# Copy project files
COPY . .

# Run app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]