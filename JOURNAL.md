# Docker TUI — Dev Journal

## What I'm building
A terminal user interface for managing Docker containers,
built with Python (uv), Textual, and the Docker SDK.

## Stack decisions
| Choice | Alternative | Reason |
|--------|-------------|--------|
| Textual | blessed, curses | Modern, async-native, CSS-based layout |
| Docker SDK | subprocess + CLI | Direct API access, no binary dependency, better error handling |
| uv | pip + venv | Fast, unified dependency and packaging tool |

## Phase 1 — Setup & scaffolding

### What I did
- Initialized project with `uv init`
- Added `textual` and `docker` dependencies via `uv add`
- Fixed project structure: renamed `docker-tui/` → `docker_tui/` (hyphen breaks imports)
- Added `__init__.py` to register the package
- Moved `pyproject.toml` and `uv.lock` to project root
- Wrote `get_client()` wrapper with friendly error handling

### What I learned

**Python packaging**
`uv run` handles editable installs automatically if `pyproject.toml`
is at the root. No need for `uv pip install -e .` in most cases.
Folder names with hyphens can't be imported — always use underscores.

**Docker SDK**
`docker.from_env()` connects via Unix socket, not the CLI binary.
It reads `DOCKER_HOST`, `DOCKER_TLS_VERIFY`, `DOCKER_CERT_PATH`
from the environment. Rancher Desktop uses `~/.rd/docker.sock`
instead of the default `/var/run/docker.sock`.

**Error handling**
`from_env()` must sit inside the `try` block — it attempts the
connection immediately, not lazily. Catching `DockerException`
and re-raising as `ConnectionError` keeps the rest of the app
decoupled from the Docker SDK's exception types.

**`if __name__ == "__main__"`**
Not repeated logic — it's a dev harness that calls `get_client()`
and prints results for manual verification. Dead code in production,
useful during development.

## Phase 2 — Container list view
_in progress..._

## Phase 3 — Container actions
_upcoming..._

## Phase 4 — Polish & edge cases
_upcoming..._
