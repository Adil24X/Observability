import random
import time

from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Observability Demo API")

# Exposes request count, latency and status codes at /metrics
Instrumentator().instrument(app).expose(app)


@app.get("/")
def root():
    return {"message": "Hello from the demo API"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/slow")
def slow():
    """Random delay so the latency graph has something to show."""
    time.sleep(random.uniform(0.1, 1.5))
    return {"message": "that was slow"}


@app.get("/flaky")
def flaky():
    """Fails ~30% of the time so the error-rate graph has something to show."""
    if random.random() < 0.3:
        raise HTTPException(status_code=500, detail="random failure")
    return {"message": "lucky, it worked"}
