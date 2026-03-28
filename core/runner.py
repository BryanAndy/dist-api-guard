import asyncio
from core.validator import validate_endpoint
from core.reporter import generate_report
import os

class TestRunner:
    def __init__(self, config):
        self.config = config

    async def run(self):
        worker_id = int(os.getenv("WORKER_ID", 0))
        total_workers = int(os.getenv("TOTAL_WORKERS", 1))

        # 🧠 shard endpoints across workers
        endpoints = [
            ep for i, ep in enumerate(self.config["endpoints"])
            if i % total_workers == worker_id
        ]

        tasks = [validate_endpoint(ep) for ep in endpoints]

        results = await asyncio.gather(*tasks)
        generate_report(results)