from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from fastapi import FastAPI, Response

app = FastAPI()

PREDICTION_COUNTER = Counter(
    "predictions_total", "Number of predictions served")


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)


@app.middleware("http")
async def count_requests(request, call_next):
    response = await call_next(request)
    if request.url.path == "/predict":
        PREDICTION_COUNTER.inc()
    return response
