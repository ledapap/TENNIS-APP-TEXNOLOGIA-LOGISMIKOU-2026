FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DISPLAY=:99

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
        python3-tk tk xvfb x11vnc novnc websockify \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .

EXPOSE 6080

CMD ["sh", "-c", "Xvfb :99 -screen 0 1024x900x24 & sleep 1; x11vnc -display :99 -forever -nopw -shared -rfbport 5900 & websockify --web=/usr/share/novnc 6080 localhost:5900 & exec python assignment.py"]