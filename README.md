# ![RealWorld Example App](logo.png)

> ### Django REST Framework codebase containing real world examples (CRUD, auth, advanced patterns, etc) that adheres to the [RealWorld](https://github.com/gothinkster/realworld) spec and API.

[RealWorld](https://github.com/gothinkster/realworld)

## How it works

Standard DRF application: configuration in `config/`, business logic in `apps/`. Two apps — `users` and `articles`.

This implementation demonstrates a solution to the N+1 problem, the implementation of a custom response structure using serializers, and the application of various linters and formatters.

## Stack

| | |
|---|---|
| Runtime | Python 3.14, [Django](https://www.djangoproject.com/), [DRF](https://www.django-rest-framework.org/) |
| Auth | SimpleJWT (`Token` header scheme) |
| Admin | [Unfold](https://unfoldadmin.com) |
| Logging | [structlog](https://www.structlog.org) + django-structlog |
| Testing | [pytest](https://docs.pytest.org) + pytest-django |
| Reverse proxy | [Traefik](https://traefik.io/traefik) |
| Environment | [Docker](https://www.docker.com/), [mise](https://mise.jdx.dev), [uv](https://docs.astral.sh/uv/) |
| Linters | ruff, prek |

## Getting started

Requires `Docker` and [`just`](https://github.com/casey/just).

```bash
git clone https://github.com/spaceby/realworld-drf.git
cd realworld-drf
cp .env.prod.example .env.prod
# fill in the required variables
just up
```

Available endpoints after startup:

| URL | |
|---|---|
| `localhost/api/` | REST API |
| `localhost/api/redoc/` | API docs (ReDoc) |
| `localhost/admin/` | Admin panel |
| `localhost/health/` | Health check |
| `localhost:8080/` | Traefik dashboard |

To stop: `just down`. See all commands in `justfile`.

The project also ships a devcontainer for VS Code (Linux only).
