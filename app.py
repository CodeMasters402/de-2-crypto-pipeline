import streamlit as st, pandas as pd
from src.aggregates import latest, rolling, series
st.set_page_config(page_title="Crypto Pipeline",layout="wide")
st.title("Real-Time Crypto Pipeline")
st.caption("CoinGecko polling every minute into DuckDB, rolling aggregates live.")
try:
    rows=latest()
    df=pd.DataFrame(rows,columns=["Coin","Price USD","24h %","Market Cap","Updated"])
    st.dataframe(df,use_container_width=True)
    coin=st.selectbox("Coin chart",df["Coin"].tolist())
    s=pd.DataFrame(series(coin),columns=["ts","price"]).set_index("ts")
    st.line_chart(s)
    st.subheader("Rolling 60-minute aggregates")
    st.dataframe(pd.DataFrame(rolling(),columns=["Coin","Avg","Min","Max","Samples"]),use_container_width=True)
except Exception as e:
    st.warning(f"No data yet. Run: python -m src.poller ({e})")
