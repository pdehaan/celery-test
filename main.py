from celery.app.task import Task

from tasks import process


def main():
    result: Task = process.delay(2, 3)
    print(f"Task result = {result.get()}")
    print(result)

    result: Task = process.delay(3, 3)
    print(f"Task result = {result.get()}")
    print(result)


if __name__ == "__main__":
    main()
