FROM python:3.12-slim-bookworm AS build
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg && rm -rf /var/lib/apt/lists/*
WORKDIR /src
COPY experiments/backrow-ui/catalog.py experiments/backrow-ui/catalog.py
COPY experiments/multimedia/samples.py experiments/multimedia/samples.py
COPY experiments/youtube-probe/index.html experiments/youtube-probe/index.html
COPY deploy/dokploy/build.py deploy/dokploy/index.html deploy/dokploy/
RUN python deploy/dokploy/build.py /payload && mkdir /catalog && mv /payload/*.xml /catalog/

FROM caddy:2.11.9-alpine
COPY --from=build /payload/ /srv/
COPY --from=build /catalog/ /opt/catalog/
COPY deploy/dokploy/Caddyfile /etc/caddy/Caddyfile
COPY deploy/dokploy/start.sh /usr/local/bin/start-origin
ENTRYPOINT ["/bin/sh", "/usr/local/bin/start-origin"]
