import json
import logging
import logging.config
from logging.handlers import TimedRotatingFileHandler
from datetime import datetime, timezone
from pathlib import Path
import os

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

class JSONFormatter(logging.Formatter):
    """Render LogRecord as structured JSON with UTC timestamps."""
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
"function": record.funcName,
            "line": record.lineno,
        }
        # Include exception info (stack trace) if present
        if record.exc_info:
            payload["exception"] = self.formatException(record.exc_info)

        # Whitelist selected extra fields if present
        for key in (
            "request_id", "user_id", "model_name", "model_version",
            "latency_ms", "status_code", "path", "method"
        ):
            if key in record.__dict__:
                payload[key] = record.__dict__[key]
        return json.dumps(payload, ensure_ascii=False)


def _build_console_handler(level: int, json_console: bool) -> logging.Handler:
    handler = logging.StreamHandler()
    handler.setLevel(level)
    if json_console:
        handler.setFormatter(JSONFormatter())
    else:
        handler.setFormatter(logging.Formatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        ))
    return handler


def _build_file_handler(level: int) -> logging.Handler:
    file_handler = TimedRotatingFileHandler(
        LOG_DIR / "app.log", when="midnight", backupCount=7, encoding="utf-8"
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(JSONFormatter())
    return file_handler


def configure_logging(name: str = "MLOps_Logger") -> logging.Logger:
    """Create a logger with console + JSON file handlers.

    Respects env vars:
      - LOG_LEVEL (default INFO)
      - LOG_JSON_CONSOLE ("1" to emit JSON to console)
    """
    logger = logging.getLogger(name)
    if logger.handlers:  # avoid duplicate handlers on re-import
        return logger

    level_name = os.getenv("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)
    json_console = os.getenv("LOG_JSON_CONSOLE", "0") == "1"

    logger.setLevel(logging.DEBUG)  # capture everything; handlers filter

    console = _build_console_handler(level, json_console)
    fileh = _build_file_handler(logging.DEBUG)

    logger.addHandler(console)
    logger.addHandler(fileh)

    # Optional: don’t let messages bubble to root (prevents double prints)
    logger.propagate = False
    return logger
