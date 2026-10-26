from fastapi import FastAPI
from src.auth.validate import router as authRouter
from src.middleware.req_timer import TimeLogger
from src.core import logger
app = FastAPI()
app.add_middleware(TimeLogger)
app.include_router(authRouter)


@app.get("/")
def run():
    return "HEy"

