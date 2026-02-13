# Multi-stage build with Alpine for minimal size
FROM python:3.12-alpine AS builder

WORKDIR /app

# requirements.txt is directly in the build context
COPY requirements.txt .
RUN apk add --no-cache gcc musl-dev linux-headers && \
    pip install --user --no-cache-dir -r requirements.txt


FROM python:3.12-alpine
LABEL maintainer="Regional health DB V1.0"
LABEL description="Project 4 - persistent k8s Health Database"
LABEL version="1.0"

WORKDIR /app

# Copy Python packages from builder
COPY --from=builder /root/.local /root/.local

# Copy all app source files from current context
COPY . .

# Create data directory for persistence
RUN mkdir -p /data && chmod 777 /data
VOLUME ["/data"]

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD ["python", "healthcheck.py"]

CMD ["python", "app.py"]
