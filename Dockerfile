FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /uvx /bin/
WORKDIR /app
COPY . .
RUN uv sync --locked
ENV UV_NO_SYNC=1
ENTRYPOINT ["bash", "full_pipeline.sh"]