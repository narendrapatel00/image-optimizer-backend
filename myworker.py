from redis import Redis
from app import process_image
import time

REDIS_URL = "redis://localhost:6379/0"

def run_worker():
    print("⚡ Windows Manual Worker Started... (NO RQ WORKER, NO FORK)")

    redis_conn = Redis.from_url(REDIS_URL)

    while True:
        # Blocking pop (wait until a job is available)
        job = redis_conn.blpop("job_queue", timeout=5)

        if job:
            _, payload = job
            payload = payload.decode()

            print("📥 Job Received:", payload)

            job_id, path, filename = payload.split("|")

            print("⚡ Processing job:", job_id)

            try:
                process_image(job_id, path, filename)
                print("✅ Job Done:", job_id)

            except Exception as e:
                print("❌ Error processing job:", e)

        time.sleep(1)

if __name__ == "__main__":
    run_worker()
