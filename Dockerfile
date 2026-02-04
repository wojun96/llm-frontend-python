FROM python:3.11-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy application files
COPY config.py .
COPY app.py .
COPY templates/ ./templates/
COPY static/ ./static/

# Expose port (matching FLASK_PORT default)
EXPOSE 5000

# Set production defaults
ENV BACKEND_URL=http://backend:8082
ENV FLASK_PORT=5000
ENV FLASK_DEBUG=false

# Use gunicorn for production
CMD gunicorn --bind 0.0.0.0:${FLASK_PORT} --workers 4 app:app