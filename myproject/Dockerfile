# Use the official Python image
FROM python:3.11

# Don't buffer stdout/stderr (good for logs)
ENV PYTHONUNBUFFERED=1

# Set working directory inside the container
WORKDIR /app

# Install dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy your project code
COPY . /app/

# Run Django using Gunicorn (recommended for production)
CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
