import uuid
import json
import logging
import os
import sys
from contextvars import ContextVar
from dataclasses import dataclass
from typing import Any
from datetime import datetime

trace_id_var = ContextVar("trace_id", default="")
id_var = ContextVar("id", default="")
route_var = ContextVar("route", default="")


@dataclass
class LoggingExecutionContext:
    """Encapsulate logging context information for all log lines."""

    trace_id: str = ""
    route: str = ""

    def __init__(self, route) -> None:
        """Set all logging contextual elements on initialization."""
        self.trace_id = str(uuid.uuid4())[:8]
        self.route = route

        trace_id_var.set(self.trace_id)
        route_var.set(self.route)


class Logger:
    def __init__(self):
        self.logger = logging.getLogger("custom_logger")
        logger_level = getattr(logging, os.getenv("LOG_LEVEL", "INFO").upper())
        self.logger.setLevel(logger_level)

        if not self.logger.handlers:
            stdout_handler = logging.StreamHandler(sys.stdout)
            stdout_handler.setLevel(logger_level)
            self.logger.addHandler(stdout_handler)

    def _log(
        self, level: str, message: str = "", data: Any = None, exc_info: bool = False
    ) -> None:
        """Log a structured message to the console, optionally including exception info."""
        current_time = datetime.now().strftime("%H:%M:%S.%f")[:-3]

        log_entry = {
            "level": level,
            "message": message,
            "route": route_var.get(),
            "trace_id": trace_id_var.get(),
            "timestamp": current_time,
            "data": data,
        }

        formatted_log = json.dumps(log_entry, default=str)
        getattr(self.logger, level)(formatted_log, exc_info=exc_info)

    def debug(
        self, message: str = "", data: Any = None, exc_info: bool = False
    ) -> None:
        self._log("debug", message, data, exc_info)

    def info(self, message: str = "", data: Any = None, exc_info: bool = False) -> None:
        self._log("info", message, data, exc_info)

    def warning(
        self, message: str = "", data: Any = None, exc_info: bool = False
    ) -> None:
        self._log("warning", message, data, exc_info)

    def error(
        self, message: str = "", data: Any = None, exc_info: bool = False
    ) -> None:
        self._log("error", message, data, exc_info)

    def exception(
        self, message: str = "", data: Any = None, exc_info: bool = True
    ) -> None:
        self._log("exception", message, data, exc_info)


logger = Logger()
