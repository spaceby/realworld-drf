
checktest:
    docker build -f docker/Dockerfile.test -t test-realworld-drf-api-check .
    docker run -it --rm --name test-realworld-drf-api-container-check test-realworld-drf-api-check bash

test:
    docker compose -f docker/docker-compose.test.yml up --abort-on-container-exit --exit-code-from api --build
    docker compose -f docker/docker-compose.test.yml down

up:
    docker compose -f docker/docker-compose.prod.yml up -d --build

down:
    docker compose -f docker/docker-compose.prod.yml down

shell:
    docker compose -f docker/docker-compose.prod.yml exec api bash

logs:
    docker compose -f docker/docker-compose.prod.yml logs -f

clean:
    docker volume prune
