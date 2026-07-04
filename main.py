from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request
import time
import uuid

app = FastAPI()

ALLOWED_ORIGIN = "https://dash-nufh6c.example.com"

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

EMAIL = "23f3000738@ds.study.iitm.ac.in"


@app.middleware("http")
async def add_headers(request: Request, call_next):
    start = time.perf_counter()

    response = await call_next(request)

    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = str(time.perf_counter() - start)

    return response


@app.get("/")
def home():
    return {"message": "API running"}


@app.get("/stats")
def stats(values: str):
    nums = [int(x) for x in values.split(",") if x]

    return {
        "email": EMAIL,
        "count": len(nums),
        "sum": sum(nums),
        "min": min(nums),
        "max": max(nums),
        "mean": sum(nums) / len(nums)
    }