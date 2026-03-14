## Community Hub – Discord, Telegram, Web & Desktop

This is a demo project that combines:

- A **Discord bot** using `discord.py`
- A **Telegram bot** using `aiogram`
- A **web dashboard/API** using `Flask`
- A **desktop control panel** using `tkinter`

All components share a simple configuration and communicate via HTTP APIs exposed by the Flask app.

### Structure

- `discord_bot/` – Discord bot entrypoint and handlers
- `telegram_bot/` – Telegram bot entrypoint and handlers
- `web_app/` – Flask app (API + dashboard)
- `desktop_app/` – Tkinter desktop control panel
- `shared/` – shared configuration and helper utilities

### Quick start

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and fill in your tokens/keys.
4. Run the Flask app:

   ```bash
   python -m web_app.app
   ```

5. In separate terminals, run the Discord and Telegram bots:

   ```bash
   python -m discord_bot.bot
   python -m telegram_bot.bot
   ```

6. Optionally run the desktop app:

   ```bash
   python -m desktop_app.main
   ```

