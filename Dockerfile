# Minimal base image with Python preinstalled; "slim" keeps image size down.
FROM python:3.12-slim

# Where the app will live inside the container.
WORKDIR /app

# Copy only the dependency file first. As long as requirements.txt is
# unchanged, Docker reuses the cached "pip install" layer on rebuilds,
# instead of re-downloading packages every time app code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the actual application code.
COPY app/ app/

# Run as a non-root user rather than root, for basic container security.
RUN useradd --create-home appuser
USER appuser

# Documents the port the app listens on (does not publish it by itself).
EXPOSE 8000

# 0.0.0.0 is required so the server accepts connections from outside the
# container, not just from localhost within it.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
