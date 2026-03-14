from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass
class Settings:
    discord_token: str
    telegram_token: str
    flask_host: str = "127.0.0.1"
    flask_port: int = 5000

    @property
    def api_base_url(self) -> str:
        return f"http://{self.flask_host}:{self.flask_port}"


def get_settings() -> Settings:
    return Settings(
        discord_token=os.getenv("DISCORD_BOT_TOKEN", ""),
        telegram_token=os.getenv("TELEGRAM_BOT_TOKEN", ""),
    )

