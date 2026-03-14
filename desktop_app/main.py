from __future__ import annotations

import subprocess
import sys
import threading
from pathlib import Path
from tkinter import BOTH, LEFT, RIGHT, Button, Frame, Label, Tk


ROOT = Path(__file__).resolve().parents[1]


class ControlPanel(Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Community Hub Control Panel")
        self.geometry("400x150")

        Label(self, text="Start components in separate terminals").pack(pady=10)

        btn_frame = Frame(self)
        btn_frame.pack(fill=BOTH, expand=True, padx=20)

        Button(btn_frame, text="Run Flask app", command=self.run_flask).pack(
            side=LEFT, expand=True, padx=5
        )
        Button(btn_frame, text="Run Discord bot", command=self.run_discord).pack(
            side=LEFT, expand=True, padx=5
        )
        Button(btn_frame, text="Run Telegram bot", command=self.run_telegram).pack(
            side=RIGHT, expand=True, padx=5
        )

    def _run_in_background(self, args: list[str]) -> None:
        def target() -> None:
            subprocess.Popen([sys.executable, "-m", *args], cwd=ROOT)  # nosec B603

        threading.Thread(target=target, daemon=True).start()

    def run_flask(self) -> None:
        self._run_in_background(["web_app.app"])

    def run_discord(self) -> None:
        self._run_in_background(["discord_bot.bot"])

    def run_telegram(self) -> None:
        self._run_in_background(["telegram_bot.bot"])


def main() -> None:
    app = ControlPanel()
    app.mainloop()


if __name__ == "__main__":
    main()

