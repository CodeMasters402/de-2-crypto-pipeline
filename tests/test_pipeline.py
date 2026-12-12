from src.ingest import fetch_prices, store
from src.aggregates import latest, rolling
class Resp:
    def raise_for_status(self): pass
    def json(self): return {"bitcoin":{"usd":100000,"usd_24h_change":2.5,"usd_market_cap":2e12},"ethereum":{"usd":3000,"usd_24h_change":-1,"usd_market_cap":3.6e11}}
class Sess:
    def get(self,*a,**k): return Resp()
def test_fetch():
    rows=fetch_prices(["bitcoin","ethereum"],session=Sess())
    assert len(rows)==2 and rows[0][2]==100000
def test_store_latest(tmp_path):
    p=str(tmp_path/"t.duckdb"); rows=fetch_prices(["bitcoin"],session=Sess())
    assert store(rows,p)==1
    assert latest(p)[0][0]=="bitcoin"
    assert rolling(p,60)[0][4]==1
