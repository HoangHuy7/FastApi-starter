FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y curl build-essential && rm -rf /var/lib/apt/lists/*

# Install uv from PyPI
RUN pip install uv

# Create app directory
WORKDIR /app

# Copy project files
COPY . /app

# Install dependencies from pyproject.toml
RUN uv pip install --system .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]