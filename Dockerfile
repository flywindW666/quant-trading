FROM nginx:1.27-alpine

LABEL org.opencontainers.image.title="quant-trading"
LABEL org.opencontainers.image.description="A beginner-friendly quantitative trading course with notebooks, labs, reports and a lightweight web UI."
LABEL org.opencontainers.image.source="https://github.com/flywindW666/quant-trading"

COPY . /usr/share/nginx/html
COPY docker/nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -qO- http://127.0.0.1/ >/dev/null || exit 1
