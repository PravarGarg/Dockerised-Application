# Dockerised Application

A small Python web server that runs in a Docker container.

## Run it

```bash
docker build -t hello-web .
docker run -d --name web -p 8080:8000 hello-web
```

Open http://localhost:8080

## Change the greeting

```bash
docker rm -f web
docker run -d --name web -p 8080:8000 -e NAME=Docker hello-web
```

## Stop it

```bash
docker rm -f web
```