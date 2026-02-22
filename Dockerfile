FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8000
ENV DATA_PATH=/data/message.txt

WORKDIR /app

COPY app.py /app/app.py

RUN useradd -m appuser
USER appuser

EXPOSE 8000

CMD ["python", "app.py"]
