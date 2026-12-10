import os
from dataclasses import dataclass

from telegram.ext import Application

from ._cmd import setup_commands
from ._db import Database, initialize


@dataclass(kw_only=True, frozen=True)
class Context:
    api_token: str
    database_url: str

    # Telegram webhook settings, uses polling if any of them is missing
    host: str
    port: int
    webhook_url: str
    webhook_path: str
    client_token: str

    @property
    def has_webhook(self) -> bool:
        return all((self.host, self.port > 0, self.webhook_url, self.webhook_path))


def _get_context() -> Context:
    port = os.environ.get("PORT", "")
    return Context(
        api_token=os.environ["API_TOKEN"],
        database_url=os.environ["DATABASE_URL"],
        host=os.environ.get("HOST", ""),
        port=int(port) if port else 0,
        webhook_url=os.environ.get("WEBHOOK_URL", ""),
        webhook_path=os.environ.get("WEBHOOK_PATH", ""),
        client_token=os.environ.get("CLIENT_TOKEN", ""),
    )


def main() -> int:
    context = _get_context()

    initialize(context.database_url)
    db = Database(context.database_url)

    application = Application.builder().token(context.api_token).build()

    setup_commands(application, db)

    if context.has_webhook:
        application.run_webhook(
            listen=context.host,
            port=context.port,
            url_path=context.webhook_path,
            webhook_url=context.webhook_url,
            secret_token=context.client_token or None,
        )
    else:
        application.run_polling()

    return 0
