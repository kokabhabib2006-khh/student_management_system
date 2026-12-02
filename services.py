"""Business logic and backend processing for the Student Management System."""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

STUDENT_NAME_MIN_LENGTH = 2
MIN_MARK = 0
MAX_MARK = 100
IO_WAIT_SECONDS = 2


def calculate_grade(mark: float) -> str:
    """Return a letter grade for a mark from 0 to 100."""
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise TypeError("Mark must be numeric.")
    if not MIN_MARK <= mark <= MAX_MARK:
        raise ValueError("Mark must be between 0 and 100.")
    if mark >= 80:
        return "A"
    if mark >= 70:
        return "B"
    if mark >= 60:
        return "C"
    if mark >= 50:
        return "D"
    return "F"


def _save_record(snapshot):
    time.sleep(IO_WAIT_SECONDS)
    return f"Saved sample record for {snapshot['name']}"


def _calculate_sample_grade(snapshot):
    time.sleep(IO_WAIT_SECONDS)
    return f"Calculated grade {calculate_grade(snapshot['mark'])}"


def _prepare_report(snapshot):
    time.sleep(IO_WAIT_SECONDS)
    return f"Prepared report for {snapshot['name']}"


def _send_notification(snapshot):
    time.sleep(IO_WAIT_SECONDS)
    return f"Notification prepared for {snapshot['name']}"


def _async_job(label, snapshot):
    async def work():
        await asyncio.sleep(IO_WAIT_SECONDS)
        if label == "save":
            return f"Saved sample record for {snapshot['name']}"
        if label == "grade":
            return f"Calculated grade {calculate_grade(snapshot['mark'])}"
        if label == "report":
            return f"Prepared report for {snapshot['name']}"
        return f"Notification prepared for {snapshot['name']}"
    return work()


def run_processing(mode: str) -> dict:
    """Run four independent simulated jobs and return their timings/results."""
    snapshot = {"name": "Sample Student", "mark": 85}
    jobs = [
        ("save", _save_record),
        ("grade", _calculate_sample_grade),
        ("report", _prepare_report),
        ("notification", _send_notification),
    ]
    start = time.perf_counter()

    if mode == "sequential":
        outputs = {name: function(snapshot) for name, function in jobs}
    elif mode == "threading":
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = {name: executor.submit(function, snapshot) for name, function in jobs}
            outputs = {name: future.result() for name, future in futures.items()}
    elif mode == "asyncio":
        async def run_all():
            labels = ["save", "grade", "report", "notification"]
            return await asyncio.gather(*[_async_job(label, snapshot) for label in labels])
        values = asyncio.run(run_all())
        outputs = dict(zip(["save", "grade", "report", "notification"], values))
    else:
        raise ValueError("Unsupported processing mode.")

    elapsed = round(time.perf_counter() - start, 3)
    return {"mode": mode, "elapsed_seconds": elapsed, "results": outputs}
