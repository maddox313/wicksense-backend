# Staging Flask starts as one synchronous worker. A ranged /price-history
# call holds that worker while the candle feed responds. Render then cannot
# reach /health and stops the process, which turns the browser request into
# a gateway error with no CORS header. Threads let the health check proceed
# while one history request is waiting.
worker_class = "gthread"
workers = 1
threads = 4
timeout = 120
graceful_timeout = 30
