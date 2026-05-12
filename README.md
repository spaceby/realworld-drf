# ![RealWorld Example App](logo.png)

> ### Django REST Framework codebase containing real world examples (CRUD, auth, advanced patterns, etc) that adheres to the [RealWorld](https://github.com/gothinkster/realworld) spec and API.

## [Demo](https://demo.realworld.build/) (Not mine. Mine isn't ready yet) &nbsp;&nbsp;&nbsp;&nbsp;[RealWorld](https://github.com/gothinkster/realworld)

This codebase was created to demonstrate a fully fledged fullstack application built with **Django REST Framework** including CRUD operations, authentication, routing, pagination, and more.

For more information on how to this works with other frontends/backends, head over to the [RealWorld](https://github.com/gothinkster/realworld) repo.

## How it works

Although this is a DRF implementation, the main focus is on additional libraries and tools.

unfold - Admin panel library based on apline and htmx

structlog - more customizable logs

pytest - more supported testing

a whole set of linters for everything

docker + mise + uv - environment

devcontaier - development

Otherwise, it's a regular drf with configuration in the `config` folder and code in `apps`

## Getting started

`Docker` and `just` are required.

Run `git clone https://github.com/spaceby/realworld-drf.git`

Create .env.prod and specify the required environment variables

Start server:
> just up

Stop server:
> just down

You can also open a project in devcontainer via vscode, but it must be on Linux.

See the rest of the commands in `justfile`

## Available APIs

> `localhost/admin/` : unfold admin panel
>
> `localhost/api/..` : api
>
> `localhost/health/`
>
> `localhost/api/redoc/` : api documentation
>
> `localhost:8080/` : traefik
