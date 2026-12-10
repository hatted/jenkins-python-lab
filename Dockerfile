FROM python:3.12-slim
WORKDIR /app
COPY app ./app
CMD ["python", "-c", "from app.greeting import greeting; print(greeting('container'))"]
