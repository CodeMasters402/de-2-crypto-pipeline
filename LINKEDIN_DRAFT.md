Built DE-2: a real-time crypto pipeline without the heavy streaming stack.

CoinGecko prices for 10 coins are polled every minute with Python, stored in DuckDB, and turned into rolling 60-minute aggregates (average, min, max) with SQL. A live Streamlit dashboard shows latest prices, 24h change, a per-coin chart and the rolling stats.

Why this design? The goal was streaming-analytics fundamentals — ingestion, storage, windowed aggregation, live serving — in a stack anyone can run with just Python. No Kafka, Spark or Java required.

Verified live: 40 rows ingested across 4 polls, tests 2/2 passing.

Next improvements: WebSocket feed, % move alerts, and a deployed dashboard.

#DataEngineering #Python #DuckDB #Streamlit #BuildInPublic
