# Use light weight alpine python base image
FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Prevent python compiling files to pyc and buffering output
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends gcc python3-dev && rm -rf /var/lib/apt/lists/*

# Copy and install python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose default locust web interface port
EXPOSE 8089

# Default entry point - allow override via command
ENTRYPOINT ["locust"]
