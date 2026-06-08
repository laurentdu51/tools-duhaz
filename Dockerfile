FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    pkg-config \
    default-libmysqlclient-dev \
    openssl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /mnt/projet

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /mnt/projet/static/media && \
    chmod +x entrypoint.sh

EXPOSE 8080

CMD ["./entrypoint.sh"]
