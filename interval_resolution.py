"""Provider interval aliases for the candle service.

Unknown values are rejected. They are not replaced with another timeframe.
"""

PROVIDER_INTERVALS = frozenset({
    "1min",
    "5min",
    "15min",
    "30min",
    "45min",
    "1h",
    "2h",
    "4h",
    "8h",
    "1day",
    "1week",
    "1month",
})

INTERVAL_ALIASES = {
    "1m": "1min",
    "1min": "1min",
    "5m": "5min",
    "5min": "5min",
    "15m": "15min",
    "15min": "15min",
    "30m": "30min",
    "30min": "30min",
    "45m": "45min",
    "45min": "45min",
    "1h": "1h",
    "60m": "1h",
    "60min": "1h",
    "2h": "2h",
    "4h": "4h",
    "8h": "8h",
    "1d": "1day",
    "1day": "1day",
    "1w": "1week",
    "1week": "1week",
    "1mo": "1month",
    "1month": "1month",
}


def resolve_provider_interval(interval):
    key = str(interval or "").strip().lower()
    if not key:
        return None
    mapped = INTERVAL_ALIASES.get(key)
    if mapped not in PROVIDER_INTERVALS:
        return None
    return mapped
