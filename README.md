# Required Environment Variable

* `API_TOKEN`: Telegram Bot API token
* `DATABASE_URL`: e.g. `sqlite:////tmp/database.sqlite`

# Optional Environment Variable

The bot uses webhook if all of `HOST`, `PORT`, `WEBHOOK_URL` and
`WEBHOOK_PATH` are set, otherwise it falls back to polling.

* `HOST`: webhook server bind host, e.g. `127.0.0.1`
* `PORT`: webhook server bind port, e.g. `8080`
* `WEBHOOK_URL`: public URL registered to Telegram, e.g. `https://my.host/path/to/webhook`
* `WEBHOOK_PATH`: local path served by the webhook server, e.g. `/path/to/webhook`
* `CLIENT_TOKEN`: secret token used to verify requests from Telegram

# Development

```sh
make          # create .venv with uv
make format   # format with ruff
make lint     # lint with ruff
make test
```

# Podman Compose

```sh
# prepare environment
cp .env.docker.example .env
podman compose build
podman compose up
```

The bot uses polling by default. To use webhook, set `WEBHOOK_URL`,
`WEBHOOK_PATH`, `DOCKER_HOST` and `DOCKER_PORT` in `.env`, and add the webhook
override, either by setting `COMPOSE_FILE=compose.yaml:compose.webhook.yaml` in
`.env`, or explicitly:

```sh
podman compose -f compose.yaml -f compose.webhook.yaml up
```
