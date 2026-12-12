import duckdb
from src.config import DB_PATH
def latest(path=DB_PATH):
    con=duckdb.connect(path,read_only=True)
    return con.execute("SELECT coin,price_usd,change_24h,market_cap,ts FROM prices QUALIFY ROW_NUMBER() OVER(PARTITION BY coin ORDER BY ts DESC)=1 ORDER BY market_cap DESC").fetchall()
def rolling(path=DB_PATH,minutes=60):
    con=duckdb.connect(path,read_only=True)
    return con.execute(f"SELECT coin,avg(price_usd),min(price_usd),max(price_usd),count(*) FROM prices WHERE ts>=now()-INTERVAL {int(minutes)} MINUTE GROUP BY coin ORDER BY coin").fetchall()
def series(coin,path=DB_PATH):
    con=duckdb.connect(path,read_only=True)
    return con.execute("SELECT ts,price_usd FROM prices WHERE coin=? ORDER BY ts",[coin]).fetchall()
