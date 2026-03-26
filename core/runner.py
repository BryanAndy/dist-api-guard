import asyncio
from core.validator import validate_endpoint
from core.reporter import generate_report

class TestRunner:
    def __init__(self, config):
        self.config = config

    async def run(self):
        tasks = []

        for endpoint in self.config["endpoints"]:
            tasks.append(validate_endpoint(endpoint))

        results = await asyncio.gather(*tasks)
        generate_report(results)