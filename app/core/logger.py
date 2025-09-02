from loguru import logger
import sys
from pathlib import Path

logger.add(sys.stdout, level="INFO", format="{time} | {level} | {message}")
log_dir = Path("logs")
logger.add(
    log_dir / "app.log",
    rotation="1 MB",
    retention="7 days",
    compression="zip",
    level="inifo",
    format="{time} | {level} | {message}",
)
