import requests, duckdb, os
from datetime import datetime, timezone
from src.config import COINS, API, DB_PATH

def fetch_prices(coins=COINS, session=None):
    s=session or requests
    r=s.get(API,params={"ids":",".join(coins),"vs_currencies":"usd","include_24hr_change":"true","include_market_cap":"true"},timeout=20)
    r.raise_for_status(); data=r.json(); ts=datetime.now(timezone.utc)
    rows=[]
    for c in coins:
        if c in data:
            rows.append((ts,c,float(data[c]["usd"]),float(data[c].get("usd_24h_change") or 0),float(data[c].get("usd_market_cap") or 0)))
    return rows

def init_db(path=DB_PATH):
    os.makedirs(os.path.dirname(path) or ".",exist_ok=True)
    con=duckdb.connect(path)
    con.execute("CREATE TABLE IF NOT EXISTS prices(ts TIMESTAMP, coin VARCHAR, price_usd DOUBLE, change_24h DOUBLE, market_cap DOUBLE)")
    return con

def store(rows,path=DB_PATH):
    con=init_db(path); con.executemany("INSERT INTO prices VALUES (?,?,?,?,?)",rows); con.close(); return len(rows)

def poll_once(path=DB_PATH):
    rows=fetch_prices(); return store(rows,path)
