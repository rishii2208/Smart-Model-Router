from __future__ import annotations

import logging

import structlog


def configure_logging() -> None:
    """Configure structlog for JSON-first structured logging."""

    timestamper = structlog.processors.TimeStamper(fmt="iso", utc=True)

    logging.basicConfig(level=logging.INFO, format="%(message)s")

    structlog.configure(
        processors=[
            timestamper,
            structlog.processors.add_log_level,
            structlog.processors.EventRenamer(new_event_name="message"),
            structlog.processors.dict_tracebacks,
            structlog.processors.JSONRenderer(),
        ],
        wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
        cache_logger_on_first_use=True,
    )
