"""
Configuration module — loads settings from .env file.
"""

import os
import sys
from dataclasses import dataclass
from dotenv import load_dotenv


@dataclass
class Config:
    """All bot configuration parameters."""

    # Telegram
    telegram_api_id: int
    telegram_api_hash: str
    telegram_channel: str

    # Gate.io
    gate_api_key: str
    gate_api_secret: str

    # Trading
    capital_percent: float  # 0-100
    close_delay_seconds: int
    settle: str  # 'usdt' or 'btc'
    leverage: int  # 0 = use max leverage, 1-100 = fixed leverage

    # Cache intervals (seconds)
    balance_cache_interval: int
    contract_cache_interval: int

    @classmethod
    def from_env(cls, env_path: str = ".env") -> "Config":
        """Load config from .env file. Exits if required keys are missing."""
        load_dotenv(env_path)

        required = ["TELEGRAM_API_ID", "TELEGRAM_API_HASH", "GATE_API_KEY", "GATE_API_SECRET"]
        missing = [k for k in required if not os.getenv(k)]
        if missing:
            print(f"[FATAL] Missing required env vars: {', '.join(missing)}")
            print(f"        Copy .env.example to .env and fill in your values.")
            sys.exit(1)

        return cls(
            telegram_api_id=int(os.getenv("TELEGRAM_API_ID")),
            telegram_api_hash=os.getenv("TELEGRAM_API_HASH"),
            telegram_channel=os.getenv("TELEGRAM_CHANNEL", "upbit_news"),
            gate_api_key=os.getenv("GATE_API_KEY"),
            gate_api_secret=os.getenv("GATE_API_SECRET"),
            capital_percent=float(os.getenv("CAPITAL_PERCENT", "80")),
            close_delay_seconds=int(os.getenv("CLOSE_DELAY_SECONDS", "15")),
            settle=os.getenv("SETTLE", "usdt"),
            leverage=int(os.getenv("LEVERAGE", "0")),  # 0=max, 1-100=fixed
            balance_cache_interval=int(os.getenv("BALANCE_CACHE_INTERVAL", "3")),
            contract_cache_interval=int(os.getenv("CONTRACT_CACHE_INTERVAL", "60")),
        )
