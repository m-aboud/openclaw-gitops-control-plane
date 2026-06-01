from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import os
import random
import time

APP_VERSION = os.getenv("APP_VERSION", "0.1.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "local")

REQUESTS = Counter("openclaw_requests_total", "Total API requests", ["route"])
LATENCY = Histogram("openclaw_request_latency_seconds", "Request latency", ["route"])

app = FastAPI(title="OpenClaw GitOps Demo API", version=APP_VERSION)

@app.get("/healthz")
def healthz():
    REQUESTS.labels(route="healthz").inc()
    return {"status": "ok", "version": APP_VERSION, "environment": ENVIRONMENT}

@app.get("/readyz")
def readyz():
    REQUESTS.labels(route="readyz").inc()
    return {"ready": True}

@app.get("/version")
def version():
    REQUESTS.labels(route="version").inc()
    return {"app": "demo-api", "version": APP_VERSION, "environment": ENVIRONMENT}

@app.get("/work")
def work():
    start = time.time()
    REQUESTS.labels(route="work").inc()
    simulated_latency = random.uniform(0.02, 0.25)
    time.sleep(simulated_latency)
    LATENCY.labels(route="work").observe(time.time() - start)
    return {"processed": True, "latency_seconds": simulated_latency}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
