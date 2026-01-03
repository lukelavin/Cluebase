FROM python:3.11-alpine

RUN apk update && \
    apk add --no-cache \
        gcc \
        python3-dev \
        musl-dev \
        postgresql-dev \
        libpq \
        netcat-openbsd

WORKDIR /usr/src/app

COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

COPY entrypoint.sh .
RUN chmod +x entrypoint.sh

COPY . .

CMD ["./entrypoint.sh"]
