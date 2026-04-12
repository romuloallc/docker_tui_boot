# Boots.dev Personal Project - DevOps Path

# Docker TUI

A terminal user interface for managing Docker containers,
built with Python, Textual, and the Docker SDK.

![Python](https://img.shields.io/badge/python-3.13-blue)
![Textual](https://img.shields.io/badge/textual-8.2.3-purple)
![Docker SDK](https://img.shields.io/badge/docker_sdk-7.1.0-blue)

## Features

- List all containers (running and stopped)
- Start, stop, restart, and remove containers
- View container logs in real time
- Auto-refresh container status
- Keyboard-driven interface

> Some features are still in development — see roadmap below.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- Docker daemon running (Docker Desktop, Rancher Desktop, or Linux daemon)

## Installation

```bash
git clone https://github.com/your-username/docker-tui.git
cd docker-tui
uv sync
```

## Usage

```bash
uv run python -m docker_tui.main
```

### Non-standard Docker socket (Rancher Desktop, Podman)

If your Docker daemon uses a non-default socket path, set `DOCKER_HOST`
before running:

```bash
# Rancher Desktop (macOS)
export DOCKER_HOST=unix://$HOME/.rd/docker.sock

# Then run
uv run python -m docker_tui.main
```

Add the `export` line to your `~/.zshrc` to make it permanent.

## Project structure
```bash
docker-tui/
├── docker_tui/
│   ├── init.py
│   ├── app.py        # Textual app and UI layer
│   ├── client.py     # Docker SDK wrapper
│   └── main.py       # Entry point
├── pyproject.toml
├── uv.lock
├── JOURNAL.md        # Engineering decisions and learnings
├── RUBBER_DUCK.md    # Rubber duck debugging log
└── README.md
```

## Roadmap

- [x] Project setup and Docker SDK connection
- [ ] Container list view with auto-refresh
- [ ] Container actions (start, stop, restart, remove)
- [ ] Log viewer
- [ ] Help modal and keybind legend
- [ ] Package as installable CLI tool

## Development

This project follows [Conventional Commits](https://www.conventionalcommits.org/).
Rubber duck debugging sessions are logged in `RUBBER_DUCK.md`.
Engineering decisions and learnings are tracked in `JOURNAL.md`.

## License

MIT
