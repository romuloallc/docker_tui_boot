# 🦆 Rubber Duck Log

A record of rubber duck debugging sessions during the Docker TUI build.
Each entry captures the question, my answer, and what the answer revealed.

---

## Phase 1 — Setup & scaffolding

### Step 1 — Why Textual over curses? Why Docker SDK over CLI?
**Question:** Why textual over blessed or curses? What does the Docker SDK
give you that the CLI wrapper doesn't?

**My answer:** Textual is a modern high-level framework for desktop-like
applications in the terminal. The Docker SDK allows you to call API endpoints
directly from code — more granular control, better error handling, and it
doesn't need the docker binary installed.

**What it revealed:** The SDK point needed more precision — the SDK still
requires the Docker daemon running via socket. It just doesn't need the
`docker` CLI binary. Distinction matters when writing error messages.

---

### Step 2 — What does `from_env()` actually do?
**Question:** What does `docker.from_env()` actually do under the hood?
Where does it look for the daemon socket, and what's the difference in
behavior on macOS (Docker Desktop) vs Linux?

**My answer:** `from_env()` connects to the Docker daemon via a Unix socket,
reading the socket path and TLS config from environment variables, defaulting
to the local system socket if none are set.

**What it revealed:** Proven in practice — `from_env()` looks for the socket
file on disk. No socket file = no daemon = `FileNotFoundError`. Rancher
Desktop uses `~/.rd/docker.sock` instead of the default `/var/run/docker.sock`,
requiring `DOCKER_HOST` to be set explicitly.

**Real error encountered:** `FileNotFoundError(2, 'No such file or directory')`

**Fix:** `export DOCKER_HOST=unix://$HOME/.rd/docker.sock`

---

### Step 2 — Where does the `try` block live?
**Question:** If `get_client()` raises a `ConnectionError`, who handles it
in production? And who handles it in the `if __name__` block?
Are they the same handler?

**My answer:** In production, `app.py` will handle it — showing an error
banner in the TUI. In the `if __name__` block, the local `try/except`
handles it and prints to the terminal. Different handlers, different
contexts, same exception type.

**What it revealed:** `from_env()` must live inside the `try` block —
it attempts the connection immediately, not lazily. Had it outside,
the exception bypassed the handler entirely.

---

### Step 3 — `compose()` vs `on_mount()`
**Question:** What is the difference between `compose()` and `on_mount()`
in Textual? When does each run, and which one should you use to build
your initial widget tree?

**My answer:** _(in progress)_

---

## Phase 2 — Container list view
_upcoming..._

## Phase 3 — Container actions
_upcoming..._

## Phase 4 — Polish & edge cases
_upcoming..._

---

## Duck insights summary

| Step | Key insight |
|------|-------------|
| 1 | SDK ≠ no daemon. It still needs the socket, just not the binary. |
| 2 | `from_env()` is eager — it connects immediately, so it must be inside `try`. |
| 2 | Socket path differs per runtime — Rancher, Docker Desktop, and Linux all differ. |
| 2 | Error messages should be actionable — hint at `DOCKER_HOST` when connection fails. |
| 3 | _(in progress)_ |
