# API Gateway — Django REST Framework
FROM python:3.12-alpine

WORKDIR /app

# Install system dependencies
RUN apk add --no-cache --virtual .build-deps gcc musl-dev

# Copy and install Python dependencies first (better caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    apk --purge del .build-deps

# Copy source code (changes frequently, so last)
COPY src/ ./src/

EXPOSE 8000

# Run Django development server
CMD ["python", "src/manage.py", "runserver", "0.0.0.0:8000"]