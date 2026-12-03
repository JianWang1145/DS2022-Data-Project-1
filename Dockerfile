FROM python:3.13-slim
LABEL org.opencontainers.image.source="https://github.com/JianWang1145/DS2022-Data-Project-1"
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /uvx /bin/
WORKDIR /app
COPY . .
RUN uv sync --locked
ENV UV_NO_SYNC=1
ENTRYPOINT ["bash", "full_pipeline.sh"]