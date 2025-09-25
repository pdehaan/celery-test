from time import sleep

from celery_app import app

app.conf.beat_schedule = {
    "add-every-10-seconds": {
        "task": "tasks.heartbeat",
        "schedule": 10.0,
        "args": ("heartbeat",),
    },
}
app.conf.timezone = "UTC"


@app.task
def process(x: int, y: int) -> int:
    i = 0
    while i < 3:
        sleep(i)
        i += 1
        print("Processing...")
    return x**2 + y**2


@app.task
def heartbeat(msg: str) -> str:
    return f"Echoing msg={msg}"
