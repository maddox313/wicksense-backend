# Production candle service. A ranged /price-history call holds a synchronous
# worker until the candle feed responds, and Render then misses /health.
# Threads let the health check proceed during a 30-day, 90-day, six-month,
# or one-year subscriber history request. This file is prepared for an
# authorized production deploy and is not active on the live service yet.
worker_class = "gthread"
workers = 1
threads = 4
timeout = 120
graceful_timeout = 30
