from __future__ import annotations

import asyncio
import discord
from discord.ext import commands

from shared.config import get_settings


settings = get_settings()
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready() -> None:
    print(f"[Discord] Logged in as {bot.user} (id={bot.user.id})")  # type: ignore[union-attr]


@bot.command()
async def ping(ctx: commands.Context) -> None:
    await ctx.send("Pong from Discord bot!")


async def main() -> None:
    if not settings.discord_token:
        raise RuntimeError("DISCORD_BOT_TOKEN is not set in the environment.")

    await bot.start(settings.discord_token)


if __name__ == "__main__":
    asyncio.run(main())

