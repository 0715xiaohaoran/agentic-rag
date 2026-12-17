"""统一日志配置：所有模块通过 get_logger(__name__) 获取 logger。"""

import logging
import sys

from app.core.config import settings

_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

_configured = False


def configure_logging() -> None:
    """在应用启动时调用一次，幂等。"""
    global _configured
    if _configured:
        return

    level = settings.log_level.upper()

    logging.basicConfig(
        level=level,
        format=_LOG_FORMAT,
        datefmt=_DATE_FORMAT,
        stream=sys.stdout,
        force=True,
    )

    # uvicorn 启动时会自己给这几个 logger 装 handler 并关闭向上传递，否则它们的输出是另一套格式。
    for noisy in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logger = logging.getLogger(noisy)
        logger.handlers.clear()
        logger.propagate = True
        logger.setLevel(level)

    _configured = True


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
