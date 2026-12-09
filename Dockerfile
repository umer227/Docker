# Python base image
FROM python:3.11-slim

# Working directory inside the container
WORKDIR /app

# Install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Flask runs on port 5000
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]