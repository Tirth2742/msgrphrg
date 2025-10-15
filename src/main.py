import asyncio
from src.utils.file_utils import ensure_directories, validate_config_file
from src.pipeline.validate_env import validate_env
from src.pipeline.index_runner import run_indexing

async def main():
    ensure_directories()
    validate_config_file("settings.yaml")
    validate_env()

    await run_indexing("settings.yaml")

if __name__ == "__main__":
    asyncio.run(main())
