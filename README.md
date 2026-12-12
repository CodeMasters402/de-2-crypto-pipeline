# DE-2 Real-Time Crypto Pipeline

Polls CoinGecko prices for 10 coins every minute, stores them in DuckDB, computes rolling aggregates, and serves a live Streamlit dashboard. No Kafka/Spark needed: same streaming-analytics story, runs anywhere Python runs.

## Architecture
CoinGecko API -> Python poller (60s) -> DuckDB prices table -> rolling aggregates (SQL) -> Streamlit dashboard (latest prices, per-coin chart, 60-min avg/min/max).

## Setup
```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m src.poller      # terminal 1: ingest
.venv/bin/streamlit run app.py      # terminal 2: dashboard
.venv/bin/pytest -q                 # tests
```

## Key results
- Live ingest verified against CoinGecko (10 coins/minute).
- Rolling aggregates computed in DuckDB SQL.
- Tests cover fetch parsing, storage, latest and rolling queries.

## What I would improve next
- WebSocket feed instead of polling, alerting on % moves, deploy dashboard, partition storage by day.

## Dashboard
![Dashboard](assets/dashboard.png)

![Dashboard demo](assets/dashboard.gif)
