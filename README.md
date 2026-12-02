# Local DevOps service

Run these commands from the project folder in a Linux or WSL shell with Docker Compose available.

## Start

```sh
docker compose up --build -d --wait
```

## Verify

```sh
curl -fsS http://127.0.0.1:8080/healthz && echo
curl -fsS http://127.0.0.1:8080/hello && echo
docker compose ps
```

Expect `{"status": "ok"}`, `{"message": "hello"}`, and a container marked `healthy` with port 8080 published on loopback.

## Demonstrate crash recovery

Interrupt the Python process from inside the container. Python exits with an error and Docker's `on-failure` policy restarts it.

```sh
id=$(docker compose ps -q api)
docker inspect -f '{{.RestartCount}} {{.State.Health.Status}}' "$id"
docker compose exec -T api python -c 'import os, signal; os.kill(1, signal.SIGINT)'
```

After a few seconds, run the checks below. The same container should have a higher restart count, report `healthy`, and serve the greeting again.

```sh
docker inspect -f '{{.RestartCount}} {{.State.Health.Status}}' "$id"
curl -fsS http://127.0.0.1:8080/hello && echo
```

## Clean up

```sh
docker compose down --rmi local
```
