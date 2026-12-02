# Observability Stack: FastAPI + Prometheus + Grafana

A small DevOps project: run an API in Docker, collect its metrics with Prometheus,
and visualise them in Grafana. Everything starts with one command.

```
 loadtest.sh ──► FastAPI (:8000) ◄── scrapes /metrics ── Prometheus (:9090) ◄── Grafana (:3000)
```

## Run it

```bash
docker compose up --build
```

| Service    | URL                           |
|------------|-------------------------------|
| API        | http://localhost:8000/docs    |
| Prometheus | http://localhost:9090         |
| Grafana    | http://localhost:3000 (admin / admin) |

In a second terminal, generate traffic:

```bash
./loadtest.sh
```

## See the data

Open **Grafana → Explore** (Prometheus is already connected) and try these queries:

- Requests per second:
  `sum(rate(http_requests_total[1m])) by (handler)`
- Error rate (5xx):
  `sum(rate(http_requests_total{status="5xx"}[1m]))`
- p95 latency:
  `histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[1m])) by (le))`

Then click **Add to dashboard** to turn each into a panel.

Also check **Prometheus → Status → Targets** to confirm `demo-api` is `UP`.

## What each file does

- `app/main.py` – FastAPI app; `/slow` and `/flaky` fake latency and errors
- `Dockerfile` – builds the API image (non-root user)
- `docker-compose.yml` – runs API + Prometheus + Grafana together
- `prometheus/prometheus.yml` – tells Prometheus to scrape the API every 5s
- `grafana/provisioning/` – auto-connects Grafana to Prometheus
- `.github/workflows/ci.yml` – builds the image and smoke-tests it on every push

## Extension ideas

1. Add an **alert rule** in Prometheus for error rate > 10%
2. Add **Alertmanager** and send alerts to Slack or email
3. Add **node-exporter** + cAdvisor to monitor the host and containers
4. Push the image to **Docker Hub / GHCR** from the GitHub Actions workflow
5. Deploy the same stack to an **AWS EC2** instance, then move it to **Kubernetes**
