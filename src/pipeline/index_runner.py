import asyncio
from graphrag.api.index import build_index
from graphrag.config.load_config import load_config

from src.utils.logger import get_logger
from pathlib import Path

async def run_indexing(config_path: str):
    logger = get_logger("graphrag_indexing")
    logger.info("Loading GraphRAG configuration...")
    config_path = Path(r"D:/project/modulargraphrag/msgrphrg/settings.yaml")

    # Load configuration (non-async)
    root_dir = config_path.parent.resolve()
    config = load_config(root_dir=root_dir, config_filepath=Path(config_path))
    logger.info("Config loaded successfully.")

    logger.info("Starting indexing pipeline...")
    try:
        result = await build_index(config)
        logger.info("Indexing completed successfully.")

        # ✅ Handle new PipelineRunResult structure
        if hasattr(result, "summaries"):
            logger.info("Pipeline stage summaries:")
            for stage, summary in result.summaries.items():
                logger.info(f"Stage: {stage} | Status: {summary.get('status', 'unknown')}")
        else:
            logger.info("Indexing run complete (no stage summaries found).")

    except Exception as e:
        logger.exception(f"Indexing failed: {e}")

