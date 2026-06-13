FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

ENV PORT=5000
ENV PONG_MESSAGE="Pong!"
ENV INSTANCE_NAME="default"

EXPOSE ${PORT}

CMD ["python", "app.py"]
