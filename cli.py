import yaml
import asyncio
from core.runner import TestRunner

def main():
    with open("configs/config.yaml") as f:
        config = yaml.safe_load(f)

    runner = TestRunner(config)
    asyncio.run(runner.run())

if __name__ == "__main__":
    main()