# Recipe Azure uses to package the server into a container.
FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PORT=8000 \
    SERVER_FILE=solution/server.py
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["sh", "-c", "python run.py \"$SERVER_FILE\""]
