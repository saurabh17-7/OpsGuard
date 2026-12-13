FROM ubuntu:24.04

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    python3 fortune-mod fortunes-min cowsay && \
    rm -rf /var/lib/apt/lists/*

ENV PATH="/usr/games:${PATH}"

WORKDIR /app

COPY app.py .

EXPOSE 4499

CMD ["python3", "-u", "app.py"]
