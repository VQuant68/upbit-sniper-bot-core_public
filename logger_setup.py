"""
Logging setup — millisecond-precision timestamps for latency tracking.
"""

import logging
import sys
from datetime import datetime


class MillisecondFormatter(logging.Formatter):
    """Custom formatter with millisecond timestamps."""

    def formatTime(self, record, datefmt=None):
        ct = datetime.fromtimestamp(record.created)
        return ct.strftime("%Y-%m-%d %H:%M:%S.") + f"{int(record.msecs):03d}"


def setup_logger(name: str = "sniper", log_file: str = "sniper.log") -> logging.Logger:
    """Create a logger with console + file output, millisecond precision."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Avoid duplicate handlers on re-init
    if logger.handlers:
        return logger

    fmt = MillisecondFormatter(
        fmt="%(asctime)s | %(levelname)-7s | %(name)-12s | %(message)s"
    )

    # Console handler
    ch = logging.StreamHandler(sys.stdout)
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File handler
    fh = logging.FileHandler(log_file, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    return logger
